"""Trang web "Gỡ sai" — chỉ dùng thư viện chuẩn. Chạy trên máy hoặc deploy (Render, xem docs/deploy.md).

  python codebase/web.py            mở http://localhost:8080
  python codebase/web.py 9000       đổi cổng

Biến môi trường (deploy):
  PORT              cổng (Render tự đặt) — có PORT thì server nghe 0.0.0.0, không có thì chỉ 127.0.0.1
  MODEL_PROVIDER, MODEL_NAME, API_KEY    như .env (xem codebase/ai.py)
  DB_PATH           file SQLite lưu lượt dùng (mặc định data/gosai_runs.sqlite — không commit)
  DAILY_AI_LIMIT    tối đa số lượt gọi AI mỗi ngày cho cả trang (mặc định 300)
  IP_AI_PER_HOUR    tối đa số lượt gọi AI mỗi giờ cho một IP (mặc định 20)
  ADMIN_TOKEN       bật /api/export.csv?token=… để nhóm tải dữ liệu thô (bỏ trống = tắt)

Mọi lượt gỡ sai / nộp câu tương tự đi qua đúng agent.answer() (cùng luồng, cùng chặn rủi ro với eval).
Đáp án câu tương tự KHÔNG gửi xuống trình duyệt trước khi học viên nộp; đáp án câu gốc chỉ trả sau khi
học viên đã chọn (giống trang pre-class). Không lưu tên, email, IP; lời giải thích chỉ lưu khi học viên đồng ý.
"""
import collections
import csv
import datetime
import io
import json
import os
import re
import sqlite3
import sys
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse, parse_qs

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)

import tracing  # noqa: E402
from agent import answer  # noqa: E402
from tools import _load, get_question, get_passage, list_misconceptions, get_twin_question, check_answer  # noqa: E402
import ai  # noqa: E402

PAGE = os.path.join(HERE, "web", "index.html")
DB_PATH = os.environ.get("DB_PATH") or os.path.join(ROOT, "data", "gosai_runs.sqlite")
DAILY_AI_LIMIT = int(os.environ.get("DAILY_AI_LIMIT") or 300)
IP_AI_PER_HOUR = int(os.environ.get("IP_AI_PER_HOUR") or 20)
ADMIN_TOKEN = (os.environ.get("ADMIN_TOKEN") or "").strip()

AGENT_LOCK = threading.Lock()   # tracing dùng trạng thái chung → mỗi lúc một lượt agent
DB_LOCK = threading.Lock()
RATE_LOCK = threading.Lock()
_ip_hits = collections.defaultdict(collections.deque)
_day = {"date": None, "count": 0}

ID_RE = re.compile(r"^[A-Za-z0-9_-]{1,40}$")
BRANCHES = ("chi_dap_an", "go_sai")


# ---------------------------------------------------------------- lưu trữ (SQLite, ẩn danh)

def db():
    con = sqlite3.connect(DB_PATH, timeout=10)
    con.row_factory = sqlite3.Row
    return con


def init_db():
    os.makedirs(os.path.dirname(DB_PATH) or ".", exist_ok=True)
    with DB_LOCK, db() as con:
        con.execute("""CREATE TABLE IF NOT EXISTS events (
            id INTEGER PRIMARY KEY AUTOINCREMENT, ts TEXT NOT NULL, learner TEXT, session TEXT,
            mode TEXT, type TEXT NOT NULL, qid TEXT, data TEXT)""")


def clean_id(v):
    v = str(v or "")
    return v if ID_RE.match(v) else ""


def log_event(body, typ, qid, data):
    row = (datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
           clean_id(body.get("learner")), clean_id(body.get("session")),
           body.get("mode") if body.get("mode") in ("on_tap", "thu_nghiem", "le") else "le",
           typ, qid, json.dumps(data, ensure_ascii=False))
    try:
        with DB_LOCK, db() as con:
            con.execute("INSERT INTO events (ts, learner, session, mode, type, qid, data) VALUES (?,?,?,?,?,?,?)", row)
    except sqlite3.Error as e:  # lưu lỗi thì vẫn phục vụ học viên
        sys.stderr.write("  [db] %s\n" % e)


def all_events():
    with DB_LOCK, db() as con:
        return [dict(r, data=json.loads(r["data"] or "{}")) for r in con.execute("SELECT * FROM events ORDER BY id")]


# ---------------------------------------------------------------- chặn spam / giữ hạn mức gói miễn phí

def client_ip(handler):
    fwd = handler.headers.get("X-Forwarded-For", "")
    return (fwd.split(",")[0].strip() if fwd else handler.client_address[0]) or "?"


def take_ai_slot(ip):
    """Trả None nếu được gọi AI, hoặc câu báo lý do bị chặn."""
    now, today = time.time(), datetime.date.today().isoformat()
    with RATE_LOCK:
        if _day["date"] != today:
            _day.update(date=today, count=0)
        if _day["count"] >= DAILY_AI_LIMIT:
            return "Hôm nay trang đã dùng hết %d lượt gọi AI. Quay lại vào ngày mai nhé." % DAILY_AI_LIMIT
        q = _ip_hits[ip]
        while q and now - q[0] > 3600:
            q.popleft()
        if len(q) >= IP_AI_PER_HOUR:
            return "Bạn đã gỡ sai %d lần trong một giờ qua — nghỉ một chút rồi thử lại nhé." % IP_AI_PER_HOUR
        q.append(now)
        _day["count"] += 1
    return None


# ---------------------------------------------------------------- gọi agent

def public_q(q):
    """Câu hỏi gửi xuống trình duyệt: không có answer, không có loi_giai."""
    return {"qid": q["qid"], "de": q["de"], "options": q["options"]}


def tag(out, name):
    m = re.search(r"\[%s=([^\]]*)\]" % name, out)
    return m.group(1).strip() if m else None


def line(out, prefix):
    for ln in out.splitlines():
        if ln.startswith(prefix):
            return ln[len(prefix):].strip()
    return None


def run_agent(payload):
    with AGENT_LOCK:
        tracing.begin("web")
        t0 = time.perf_counter()
        try:
            out, err = answer(json.dumps(payload, ensure_ascii=False))["output"], None
        except Exception as e:  # lỗi gọi model: báo cho người dùng, không sập server
            out, err = "", "%s: %s" % (type(e).__name__, str(e)[:300])
        s, _ = tracing.end()
    meta = {"model": ", ".join(s["models"]) or "—", "model_calls": s["model_calls"],
            "tool_calls": s["tool_calls"], "tokens_in": s["tokens_in"], "tokens_out": s["tokens_out"],
            "latency_s": round(time.perf_counter() - t0, 1)}
    return out, err, meta


def friendly(err):
    if "429" in err:
        return "Hết lượt gọi AI miễn phí của nhà cung cấp lúc này. Thử lại sau, hoặc bỏ qua và làm thẳng câu tương tự."
    if "Timeout" in err or "timed out" in err:
        return "AI trả lời quá lâu. Thử lại nhé."
    return "Gọi AI bị lỗi. Thử lại sau ít phút."


# ---------------------------------------------------------------- API

def api_questions(_body, _h):
    items = []
    for kc, block in _load().items():
        for q in block["questions"]:
            if q["loai"] == "goc":
                items.append(dict(public_q(q), kc=kc, bai=block.get("bai", "")))
    return {"questions": items, "model": ai.MODEL_NAME or "fake", "provider": ai.MODEL_PROVIDER}


def api_root_check(body, _h):
    """Câu gốc chấm bằng code (check_answer), như trang pre-class: hiện đáp án + lời giải ngay."""
    r = check_answer(str(body.get("qid", "")), str(body.get("chosen", "")))
    if r is None:
        return {"error": "Không có câu này."}
    log_event(body, "root", r["qid"], {"chosen": str(body.get("chosen", ""))[:1], "dung": r["dung"]})
    return r


def api_diagnose(body, h):
    qid = str(body.get("qid", ""))
    blocked = take_ai_slot(client_ip(h))
    if blocked:
        return {"error": blocked, "blocked": True}
    explanation = str(body.get("explanation", ""))[:1000]
    payload = {"qid": qid, "chosen": str(body.get("chosen", "")), "explanation": explanation,
               "done": [x for x in (body.get("done") or []) if isinstance(x, str)][:10]}
    out, err, meta = run_agent(payload)
    if err:
        log_event(body, "diagnose_error", qid, {"error": err[:120]})
        return {"error": friendly(err), "meta": meta}
    q = get_question(qid) or {}
    by_id = {m["id"]: m for m in list_misconceptions(q.get("kc", ""))}
    kieu, phu, ma, twin_id = tag(out, "kieu_nham"), tag(out, "kieu_phu"), tag(out, "ma_doan"), tag(out, "cau_tuong_tu")
    p = get_passage(ma) if ma and ma != "khong" else None
    twin = get_question(twin_id) if twin_id and twin_id != "het" else None
    data = {"kieu_nham": kieu, "kieu_phu": phu, "ma_doan": ma, "ngoai_pham_vi": "[ngoai_pham_vi=1]" in out,
            "do_dai_giai_thich": len(explanation), "tokens_in": meta["tokens_in"], "tokens_out": meta["tokens_out"],
            "latency_s": meta["latency_s"], "model": meta["model"]}
    if body.get("consent") is True:
        data["giai_thich"] = explanation
    log_event(body, "diagnose", qid, data)
    return {
        "kieu_nham": kieu,
        "kieu_mo_ta": by_id[kieu]["mo_ta"] if kieu in by_id else None,
        "kieu_phu": phu, "kieu_phu_mo_ta": by_id[phu]["mo_ta"] if phu in by_id else None,
        "goi_y": line(out, "Gợi ý (AI):"),
        "luu_y": line(out, "Lưu ý:"),
        "ngoai_pham_vi": "[ngoai_pham_vi=1]" in out,
        "doan": {"code": p["code"], "tieu_de": p["tieu_de"], "text": p["text"]} if p else None,
        "twin": public_q(twin) if twin else None,
        "het_cau": not twin and kieu not in ("khong_ho_tro", "khong_can"),
        "raw": out, "meta": meta,
    }


def api_twin_check(body, _h):
    twin_qid, chosen = str(body.get("twin_qid", "")), str(body.get("chosen", ""))
    out, err, meta = run_agent({"twin_qid": twin_qid, "chosen": chosen})
    if err:
        return {"error": friendly(err), "meta": meta}
    q = get_question(twin_qid) or {}
    res = check_answer(q.get("qid", ""), chosen) or {}
    draft = re.search(r'"(Em đã đọc lại bài[^"]*)"', out)
    branch = body.get("branch") if body.get("branch") in BRANCHES + ("go_sai_loi",) else None
    log_event(body, "twin", str(body.get("root_qid", ""))[:20], {
        "twin_qid": twin_qid, "chosen": chosen[:1], "dung": bool(res.get("dung")), "branch": branch,
        "lan": int(body.get("attempt") or 1)})
    return {"ket_qua": tag(out, "ket_qua"), "answer": res.get("answer"), "loi_giai": res.get("loi_giai"),
            "ta_draft": draft.group(1) if draft else None, "meta": meta}


def api_next_twin(body, _h):
    """Câu tương tự kế tiếp — code chọn (get_twin_question), không gọi model."""
    q = get_question(str(body.get("qid", "")))
    if not q:
        return {"twin": None}
    t = get_twin_question(q["kc"], [q["qid"]] + [x for x in (body.get("done") or []) if isinstance(x, str)])
    return {"twin": public_q(t) if t else None}


def api_stats(_body, _h):
    ev = all_events()
    bank = _load()
    kc_of = {q["qid"]: kc for kc, b in bank.items() for q in b["questions"]}
    mis = {m["id"]: m["mo_ta"] for b in bank.values() for m in b["misconceptions"]}
    exp = {b: {"n": 0, "dung": 0} for b in BRANCHES}
    for e in ev:  # chỉ số học: lượt đầu làm câu tương tự, trong phiên thử nghiệm
        d = e["data"]
        if e["type"] == "twin" and e["mode"] == "thu_nghiem" and d.get("lan") == 1 and d.get("branch") in exp:
            exp[d["branch"]]["n"] += 1
            exp[d["branch"]]["dung"] += 1 if d.get("dung") else 0
    by_kc = collections.OrderedDict((kc, {"kc": kc, "bai": b.get("bai", ""), "lam": 0, "sai": 0, "go_duoc": 0,
                                          "go_n": 0}) for kc, b in bank.items())
    for e in ev:
        kc = kc_of.get(e["qid"] or "")
        if not kc:
            continue
        if e["type"] == "root":
            by_kc[kc]["lam"] += 1
            by_kc[kc]["sai"] += 0 if e["data"].get("dung") else 1
        if e["type"] == "twin" and e["data"].get("lan") == 1 and e["data"].get("branch") in ("go_sai", None):
            by_kc[kc]["go_n"] += 1
            by_kc[kc]["go_duoc"] += 1 if e["data"].get("dung") else 0
    diag = [e["data"] for e in ev if e["type"] == "diagnose"]
    kinds = collections.Counter(d.get("kieu_nham") for d in diag)
    top = [{"id": k, "mo_ta": mis[k], "n": n} for k, n in kinds.most_common() if k in mis][:8]
    tok = [d.get("tokens_in", 0) + d.get("tokens_out", 0) for d in diag if d.get("tokens_in")]
    lat = [d.get("latency_s", 0) for d in diag if d.get("latency_s")]
    return {
        "learners": len({e["learner"] for e in ev if e["learner"]}),
        "sessions": len({e["session"] for e in ev if e["session"]}),
        "experiment": exp,
        "by_kc": list(by_kc.values()),
        "top_misconceptions": top,
        "diagnose": {"n": len(diag), "chua_xac_dinh": kinds.get("chua_xac_dinh", 0),
                     "bam_nham": kinds.get("bam_nham", 0),
                     "ngoai_pham_vi": sum(1 for d in diag if d.get("ngoai_pham_vi")),
                     "avg_tokens": round(sum(tok) / len(tok)) if tok else 0,
                     "avg_latency_s": round(sum(lat) / len(lat), 1) if lat else 0},
        "ai_today": _day["count"] if _day["date"] == datetime.date.today().isoformat() else 0,
        "daily_limit": DAILY_AI_LIMIT,
    }


def export_csv():
    buf = io.StringIO()
    w = csv.writer(buf)
    w.writerow(["id", "ts", "learner", "session", "mode", "type", "qid", "data"])
    for e in all_events():
        w.writerow([e["id"], e["ts"], e["learner"], e["session"], e["mode"], e["type"], e["qid"],
                    json.dumps(e["data"], ensure_ascii=False)])
    return buf.getvalue().encode("utf-8-sig")


POST_ROUTES = {"/api/root-check": api_root_check, "/api/diagnose": api_diagnose,
               "/api/twin-check": api_twin_check, "/api/next-twin": api_next_twin}
GET_ROUTES = {"/api/questions": api_questions, "/api/stats": api_stats}


class Handler(BaseHTTPRequestHandler):
    server_version = "GoSai/1.0"

    def _send(self, code, body, ctype="application/json; charset=utf-8", extra=None):
        data = body if isinstance(body, bytes) else json.dumps(body, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Referrer-Policy", "no-referrer")
        for k, v in (extra or {}).items():
            self.send_header(k, v)
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        url = urlparse(self.path)
        if url.path in ("/", "/index.html"):
            with open(PAGE, "rb") as f:
                return self._send(200, f.read(), "text/html; charset=utf-8")
        if url.path == "/healthz":
            return self._send(200, {"ok": True})
        if url.path == "/api/export.csv":
            token = (parse_qs(url.query).get("token") or [""])[0]
            if not ADMIN_TOKEN or token != ADMIN_TOKEN:
                return self._send(403, {"error": "forbidden"})
            return self._send(200, export_csv(), "text/csv; charset=utf-8",
                              {"Content-Disposition": "attachment; filename=gosai_events.csv"})
        fn = GET_ROUTES.get(url.path)
        if fn:
            return self._send(200, fn({}, self))
        self._send(404, {"error": "not found"})

    def do_POST(self):
        fn = POST_ROUTES.get(urlparse(self.path).path)
        if not fn:
            return self._send(404, {"error": "not found"})
        try:
            n = int(self.headers.get("Content-Length") or 0)
            if n > 20000:
                return self._send(413, {"error": "quá dài"})
            body = json.loads(self.rfile.read(n).decode("utf-8") or "{}")
            if not isinstance(body, dict):
                raise ValueError
        except ValueError:
            return self._send(400, {"error": "body phải là JSON object"})
        self._send(200, fn(body, self))

    def log_message(self, fmt, *args):
        sys.stderr.write("  %s\n" % (fmt % args))


def main():
    env_port = os.environ.get("PORT")
    port = int(sys.argv[1]) if len(sys.argv) > 1 else int(env_port or 8080)
    host = os.environ.get("HOST") or ("0.0.0.0" if env_port else "127.0.0.1")
    init_db()
    srv = ThreadingHTTPServer((host, port), Handler)
    print("Gỡ sai — http://%s:%d  (model: %s · %s)  · Thoát: Ctrl+C"
          % ("localhost" if host == "127.0.0.1" else host, port, ai.MODEL_PROVIDER, ai.MODEL_NAME or "chế độ giả"),
          flush=True)
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        print()


if __name__ == "__main__":
    main()
