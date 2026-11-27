"""Đếm bằng chứng pain "Gỡ sai" trên data/preclass (data BTC cấp, KHÔNG commit vào repo).

Chạy:  python evidence/count.py [đường dẫn tới data/preclass]
Mặc định đọc data-btc/preclass (thư mục đã nằm trong .gitignore).
Chỉ dùng thư viện chuẩn. In số đã tổng hợp + vài mã dòng ví dụ (mã đã ẩn danh).
"""
import collections as C
import csv
import json
import sys
from datetime import datetime, timedelta
from pathlib import Path

D = Path(sys.argv[1] if len(sys.argv) > 1 else "data-btc/preclass")
WINDOW = timedelta(minutes=60)  # khoảng thời gian tìm câu hỏi trợ giảng sau một lần sai
MIN_TRIES = 20                  # ý kiến thức phải có ≥ 20 lần trả lời đầu mới xếp hạng


def load(name):
    with open(D / f"{name}.csv", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def data(row):
    try:
        return json.loads(row["data"] or "{}")
    except json.JSONDecodeError:
        return {}


def ts(s):
    return datetime.fromisoformat(s)


def pct(x, n):
    return f"{x}/{n} ({100 * x / n:.1f}%)" if n else f"{x}/0"


events, answers, chat, rewards = (load(n) for n in ("events", "answers", "chat", "rewards"))
active = {r["hv"] for r in events if r["actor"] == "learner"}
print(f"Học viên có hoạt động: {len(active)}")

# ---- 1. Sai lần đầu ở phần ôn tập cuối ngày -------------------------------
review_first = [a for a in answers if a["nguon"] == "pre_post_post" and a["lan_thu"] == "1"
                and a["was_correct"] in ("True", "False")]
wrong = [a for a in review_first if a["was_correct"] == "False"]
print("\n[1] Ôn tập cuối ngày (answers.csv, nguon=pre_post_post, lan_thu=1)")
print("  Đúng lần đầu:", pct(len(review_first) - len(wrong), len(review_first)))
print("  Sai lần đầu:", len(wrong), "lần · của", len({a["hv"] for a in wrong}), "học viên")
print("  Học viên có ≥1 lần sai / học viên làm ôn tập:",
      pct(len({a["hv"] for a in wrong}), len({a["hv"] for a in review_first})))
print("  Lần sai được xem đáp án ngay (co_feedback=True):",
      pct(sum(a["co_feedback"] == "True" for a in wrong), len(wrong)))

# ---- 2. Sau khi sai, có hỏi trợ giảng trong 60 phút không ------------------
asks = C.defaultdict(list)
for c in chat:
    asks[c["hv"]].append(ts(c["asked_at"]))
followed, examples = 0, []
for a in sorted(wrong, key=lambda r: r["created_at"]):
    t = ts(a["created_at"])
    hit = any(timedelta(0) <= x - t <= WINDOW for x in asks[a["hv"]])
    followed += hit
    if not hit and len(examples) < 5:
        examples.append(a)
print("\n[2] Lần sai có câu hỏi trợ giảng (chat.csv, cùng hv) trong 60 phút sau:",
      pct(followed, len(wrong)))
print("  Ví dụ lần sai KHÔNG có câu hỏi nào sau đó:")
for a in examples:
    print(f"   - {a['id']} · {a['hv']} · {a['kc_code']} · {a['created_at'][:16]}Z")

# ---- 3. Làm lại / sửa sai --------------------------------------------------
retried = {(a["hv"], a["ref"]) for a in answers if a["lan_thu"] not in ("", "1")}
print("\n[3] Lần sai được làm lại cùng câu (lan_thu ≥ 2):",
      pct(len({(a["hv"], a["ref"]) for a in wrong} & retried), len(wrong)))
print("  Thưởng sua_sai (rewards.csv):", sum(r["hanh_vi"] == "sua_sai" for r in rewards), "lần")

# ---- 4. Ý kiến thức nhiều người sai nhất ----------------------------------
by_kc = C.defaultdict(list)
for a in answers:
    if a["nguon"] in ("pre_post_post", "video_quiz") and a["lan_thu"] == "1" \
            and a["was_correct"] in ("True", "False"):
        by_kc[(a["kc_code"], a["lesson_id"])].append(a["was_correct"] == "True")
print(f"\n[4] Ý kiến thức đúng lần đầu thấp nhất (≥{MIN_TRIES} lần trả lời đầu):")
ranked = sorted(((k, v) for k, v in by_kc.items() if len(v) >= MIN_TRIES),
                key=lambda kv: sum(kv[1]) / len(kv[1]))
for (kc, lesson), v in ranked[:5]:
    print(f"   - {kc} · {lesson} · đúng {pct(sum(v), len(v))}")

# ---- 5. Số liệu cho bảng impact (hướng so sánh) ---------------------------
print("\n[5] Hướng so sánh")
graded = {a["ref"]: a for a in answers if a["nguon"] == "chat" and a["trang_thai_cham"] == "da_cham"}
short = [c for c in chat if int(c["do_dai_cau_hoi"]) <= 15]
print("  Trợ giảng · câu hỏi ≤15 ký tự bị chấm không bám bài:",
      pct(sum(graded.get(c["id"], {}).get("rubric_bam_bai") == "0" for c in short), len(short)),
      "· học viên từng hỏi trợ giảng:", pct(len({c["hv"] for c in chat}), len(active)))
opened = {(r["hv"], data(r).get("lab_key")) for r in events if r["type"] == "lab_opened"}
done = {(r["hv"], data(r).get("lab_key")) for r in events
        if r["type"] == "lab_completed" and not data(r).get("skipped")}
print("  Mini lab · lần mở không làm xong (kể cả bấm bỏ qua):",
      pct(len(opened - done), len(opened)), "· học viên:", len({h for h, _ in opened - done}))

days = sorted({a["created_at"][:10] for a in answers})
print(f"\nKhoảng dữ liệu answers.csv: {days[0]} → {days[-1]} ({len(days)} ngày có dòng)")
