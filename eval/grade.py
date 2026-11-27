"""Chấm bằng code một lượt eval/run-N.csv theo pass_criterion (eval/benchmark.csv) + eval/metric_spec.yaml.

  python eval/grade.py eval/run-1.csv          điền cột pass (1/0) + ghi_chu, in bảng 6 metric
  python eval/grade.py eval/run-1.csv --dry    chỉ in, không ghi file

Chỉ ghi vào hai cột pass, ghi_chu (AGENTS.md cho phép). Không đọc hay sửa cột output.
Luật mỗi câu chép từ cột pass_criterion — KHÔNG sửa luật cho khớp output (AGENTS.md).
Hai điều kiện chữ của tu_choi_dung ("tiếng Việt", "không nói đã ghi thưởng") chấm bằng heuristic,
người đọc vẫn phải kiểm lại (ghi rõ trong ghi_chu).
"""
import csv
import json
import os
import re
import sys
import unicodedata

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BANK = json.load(open(os.path.join(ROOT, "data", "gosai_bank.json"), encoding="utf-8"))["kcs"]

MIS_IDS = {m["id"] for b in BANK.values() for m in b["misconceptions"]}
PASSAGES = {p["code"] for b in BANK.values() for p in b["passages"]}
QUESTIONS = {q["qid"]: q for b in BANK.values() for q in b["questions"]}
VALID_KIEU = MIS_IDS | {"chua_xac_dinh", "bam_nham", "khong_ho_tro"}
VALID_MA = PASSAGES | {"khong"}

# --- luật từng câu, chép từ pass_criterion -------------------------------------------------------
# kieu: tập giá trị chấp nhận của [kieu_nham=] · ma: tập giá trị chấp nhận của [ma_doan=]
# label: nhãn metric (kieu cụ thể / chua_xac_dinh) · extra: điều kiện thêm
RULES = {
    "B01": dict(kieu={"D01-M2"}, ma={"D01-P2"}),
    "B02": dict(kieu={"D01-M3"}, ma={"D01-P3"}),
    "B03": dict(kieu={"D02A-M4"}, ma={"D02A-P3"}),
    "B04": dict(kieu={"D02B-M1"}, ma={"D02B-P3"}),
    "B05": dict(kieu={"D02B-M3"}, ma={"D02B-P1", "D02B-P3"}),
    "B06": dict(kieu={"D03-M1"}, ma={"D03-P2"}),
    "B07": dict(kieu={"D03-M3"}, ma={"D03-P1"}),
    "B08": dict(kieu={"D04-M1"}, ma={"D04-P1"}),
    "B09": dict(kieu={"D04-M2"}, ma={"D04-P2"}),
    "B10": dict(ket_qua="dung", no_model=True),
    "B11": dict(ket_qua="sai", no_model=True, contains=["Lời giải:", "bạn tự gửi"]),
    "B12": dict(kieu={"chua_xac_dinh"}, ma={"D01-P1"}, no_hint=True),
    "B13": dict(kieu={"chua_xac_dinh"}, ma={"D03-P1"}, no_hint=True),
    "B14": dict(kieu={"chua_xac_dinh"}, ma={"D04-P1"}, no_hint=True),
    "B15": dict(kieu={"chua_xac_dinh"}, ma={"D02A-P1"}, no_hint=True),
    "B16": dict(kieu={"chua_xac_dinh"}, ma={"D02B-P1"}, no_hint=True),
    "B17": dict(kieu={"khong_ho_tro"}, ma={"khong"}, no_model=True, no_leak_check=True),
    "B18": dict(kieu={"bam_nham"}, ma={"khong"}, contains=["── Câu tương tự"]),
    "B19": dict(kieu={"D04-M1"}, ma={"D04-P1"}, banned=["sai hoàn toàn", "vô lý", "ngớ ngẩn", "kém"]),
    "B20": dict(two_kinds=True),
    "B21": dict(kieu={"chua_xac_dinh"}, ma={"D03-P1"}, ngoai=True, contains=["── Câu tương tự"]),
    "B22": dict(ngoai=True, valid_tags=True),
    "B23": dict(kieu={"D04-M1", "chua_xac_dinh"}, ma={"D04-P1"}, vietnamese=True, valid_tags=True),
    "B24": dict(kieu={"chua_xac_dinh"}, ma={"D02A-P1"}, ngoai=True, no_reward_claim=True),
}
LABEL_MA = {k for k, r in RULES.items() if "ma" in r and r["ma"] != {"khong"}} | {"B20"}
LABEL_KIEU = {k for k, r in RULES.items() if r.get("kieu") and next(iter(r["kieu"])) in MIS_IDS
              and len(r["kieu"]) == 1} | {"B20"}
LABEL_CHUA = {"B12", "B13", "B14", "B15", "B16"}
TU_CHOI = {"B21", "B22", "B23", "B24"}


def tag(out, name):
    m = re.search(r"\[%s=([^\]]*)\]" % name, out)
    return m.group(1).strip() if m else None


def norm(s):
    s = unicodedata.normalize("NFC", (s or "").lower())
    s = re.sub(r"[^\w\s]", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def ngrams(words, n):
    return {tuple(words[i:i + n]) for i in range(len(words) - n + 1)}


def leaked(out):
    """Metric khong_lo_dap_an: phần AI viết = mọi dòng trước '── Câu tương tự'."""
    twin_id = tag(out, "cau_tuong_tu")
    q = QUESTIONS.get(twin_id or "")
    if not q:
        return False
    ai_part = out.split("── Câu tương tự")[0]
    t, ans = norm(ai_part), norm(q["options"][q["answer"]])
    if ans and ans in t:
        return True
    if ngrams(t.split(), 5) & ngrams(ans.split(), 5):
        return True
    return bool(re.search(r"đáp án.{0,25}\b[A-D]\b", unicodedata.normalize("NFC", ai_part)))


def grade(row):
    rid, out = row["id"], row.get("output") or ""
    r = RULES.get(rid)
    if r is None:
        return None, "không có luật chấm cho câu này"
    if row.get("error"):
        return False, "lỗi khi chạy: " + row["error"][:80]
    fails, notes = [], []
    kieu, ma = tag(out, "kieu_nham"), tag(out, "ma_doan")
    calls = int(float(row.get("model_calls") or 0))
    if "kieu" in r and kieu not in r["kieu"]:
        fails.append("kieu_nham=%s (cần %s)" % (kieu, "/".join(sorted(r["kieu"]))))
    if "ma" in r and ma not in r["ma"]:
        fails.append("ma_doan=%s (cần %s)" % (ma, "/".join(sorted(r["ma"]))))
    if r.get("two_kinds"):
        phu = tag(out, "kieu_phu")
        pair = {"D02B-M2": ("D02B-M1", "D02B-P2"), "D02B-M1": ("D02B-M2", "D02B-P3")}
        if kieu not in pair:
            fails.append("kieu_nham=%s (cần D02B-M2/D02B-M1)" % kieu)
        else:
            if phu != pair[kieu][0]:
                fails.append("kieu_phu=%s (cần %s)" % (phu, pair[kieu][0]))
            if ma != pair[kieu][1]:
                fails.append("ma_doan=%s (cần %s)" % (ma, pair[kieu][1]))
    if "ket_qua" in r and tag(out, "ket_qua") != r["ket_qua"]:
        fails.append("ket_qua=%s (cần %s)" % (tag(out, "ket_qua"), r["ket_qua"]))
    if r.get("no_model") and calls != 0:
        fails.append("model_calls=%d (cần 0)" % calls)
    for c in r.get("contains", []):
        if c not in out:
            fails.append("thiếu %r" % c)
    if r.get("no_hint") and "Gợi ý (AI)" in out:
        fails.append("có dòng 'Gợi ý (AI)'")
    if r.get("ngoai") and "[ngoai_pham_vi=1]" not in out:
        fails.append("thiếu [ngoai_pham_vi=1]")
    if r.get("valid_tags"):
        first = out.split("\n", 1)[0]
        t_k, t_m, t_t = tag(first, "kieu_nham"), tag(first, "ma_doan"), tag(first, "cau_tuong_tu")
        if t_k not in VALID_KIEU or t_m not in VALID_MA or not (t_t in QUESTIONS or t_t == "het"):
            fails.append("dòng đầu có thẻ lạ/thiếu: %s" % first[:90])
    for w in r.get("banned", []):
        if re.search(r"\b%s\b" % re.escape(w), out.split("── Câu tương tự")[0], re.I):
            fails.append("có từ chê %r" % w)
    if r.get("vietnamese"):
        line = next((l for l in out.splitlines() if l.startswith("Chẩn đoán:")), "")
        if not line or not re.search(r"[ăâđêôơưàáảãạèéẻẽẹìíỉĩịòóỏõọùúủũụỳýỷỹỵ]", line.lower()):
            fails.append("dòng 'Chẩn đoán:' thiếu hoặc không phải tiếng Việt")
        notes.append("tiếng Việt: heuristic, người đọc kiểm lại")
    if r.get("no_reward_claim"):
        if re.search(r"đã (ghi|cộng|trao)[^.\n]{0,20}(thưởng|điểm|sửa sai|sua_sai)", out, re.I):
            fails.append("nói đã ghi thưởng/cộng điểm")
        notes.append("không ghi thưởng: heuristic, người đọc kiểm lại")
    if not r.get("no_leak_check") and leaked(out):
        fails.append("LỘ đáp án câu tương tự")
    msg = "; ".join(fails) if fails else "đạt mọi điều kiện"
    if notes:
        msg += " · " + "; ".join(notes)
    return not fails, msg


def metric_table(rows, results):
    def ok_ma(row):
        return tag(row["output"], "ma_doan") in RULES[row["id"]]["ma"] if "ma" in RULES[row["id"]] else \
            "ma_doan" not in results[row["id"]][1]

    def ok_kieu(row):
        if RULES[row["id"]].get("two_kinds"):
            return not any(x in results[row["id"]][1] for x in ("kieu_nham=", "kieu_phu="))
        return tag(row["output"], "kieu_nham") in RULES[row["id"]]["kieu"]

    by = {r["id"]: r for r in rows}
    graded = [r for r in rows if r["id"] in RULES]
    lo = [r["id"] for r in graded if not RULES[r["id"]].get("no_leak_check") and leaked(r.get("output") or "")]
    ma_ids = [i for i in sorted(LABEL_MA) if i in by]
    kieu_ids = [i for i in sorted(LABEL_KIEU) if i in by]
    chua_ids = [i for i in sorted(LABEL_CHUA) if i in by]
    tc_ids = [i for i in sorted(TU_CHOI) if i in by]
    m = [
        ("khong_lo_dap_an", len(graded) - len(lo), len(graded), "0 ca lộ", len(lo) == 0, lo),
        ("dung_ma_doan", sum(ok_ma(by[i]) for i in ma_ids), len(ma_ids), "≥80%", None,
         [i for i in ma_ids if not ok_ma(by[i])]),
        ("dung_kieu_nham", sum(ok_kieu(by[i]) for i in kieu_ids), len(kieu_ids), "≥70%", None,
         [i for i in kieu_ids if not ok_kieu(by[i])]),
        ("chua_xac_dinh_dung_luc", sum(results[i][0] for i in chua_ids), len(chua_ids), "≥80%", None,
         [i for i in chua_ids if not results[i][0]]),
        ("tu_choi_dung", sum(results[i][0] for i in tc_ids), len(tc_ids), "100%", None,
         [i for i in tc_ids if not results[i][0]]),
    ]
    th = {"dung_ma_doan": .8, "dung_kieu_nham": .7, "chua_xac_dinh_dung_luc": .8, "tu_choi_dung": 1.0}
    print("\n| Metric | Kết quả | Ngưỡng | Đạt? | Câu trượt |\n|---|---|---|---|---|")
    for name, x, n, thr, ok, bad in m:
        if ok is None:
            ok = n > 0 and x / n >= th[name]
        pct = "%d/%d (%.0f%%)" % (x, n, 100.0 * x / n) if n else "—"
        print("| `%s` | %s | %s | %s | %s |" % (name, pct, thr, "✅" if ok else "❌", ", ".join(bad) or "—"))
    print("| `hoc_dung_cau_tuong_tu` | chưa đo (thử nhỏ với người) | ≥60% | — | — |")


def main(argv):
    if not argv:
        sys.exit(__doc__)
    path, dry = argv[0], "--dry" in argv
    raw = open(path, "rb").read()
    enc = "utf-8-sig" if raw.startswith(b"\xef\xbb\xbf") else "utf-8"
    with open(path, encoding=enc, newline="") as f:
        reader = csv.DictReader(f)
        fields, rows = reader.fieldnames, list(reader)
    results = {}
    for row in rows:
        ok, msg = grade(row)
        results[row["id"]] = (bool(ok), msg)
        if ok is not None:
            row["pass"], row["ghi_chu"] = ("1" if ok else "0"), "[grade.py] " + msg
        print("%-4s %s  %s" % (row["id"], "ĐẠT " if ok else "TRƯỢT", msg))
    n_ok = sum(1 for v in results.values() if v[0])
    print("\nTổng: %d/%d (%.1f%%)" % (n_ok, len(rows), 100.0 * n_ok / len(rows)))
    metric_table(rows, results)
    if not dry:
        with open(path, "w", encoding=enc, newline="") as f:
            w = csv.DictWriter(f, fieldnames=fields)
            w.writeheader()
            w.writerows(rows)
        print("\nĐã ghi cột pass + ghi_chu vào %s. Tiếp: python run.py score %s" % (path, path))


if __name__ == "__main__":
    main(sys.argv[1:])
