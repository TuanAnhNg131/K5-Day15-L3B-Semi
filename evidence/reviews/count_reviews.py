"""Đào review công khai App Store (nguồn phụ, kiểm chéo data BTC) — chỉ thư viện chuẩn.

  python evidence/reviews/count_reviews.py            tải lại feed + đếm
  python evidence/reviews/count_reviews.py <thư mục>  đếm trên các file r_*.json đã tải

Nguồn: feed RSS công khai của Apple
  https://itunes.apple.com/us/rss/customerreviews/page=<p>/id=<app>/sortby=mostrecent/json
Feed hay trả rỗng (giới hạn lượt) — script thử lại vài vòng; trang nào vẫn rỗng thì bỏ, N là số review thật đã lấy được.
KHÔNG lưu, KHÔNG in tên người viết review (cột author bị bỏ).

Nhãn (đặt sau khi đọc thử ~30 review, áp bằng regex để người khác chạy lại ra cùng số):
  giai_thich  review nhắc tới lời giải thích / các bước / "vì sao" (khen có, chê thiếu hoặc khó hiểu)
              regex: explain|explanation|steps|show me how|understand why
"""
import glob
import json
import os
import re
import sys
import tempfile
import urllib.request

APPS = {"546473125": "Quizlet", "919087726": "Photomath", "469863705": "Khan Academy"}
PAGES = range(1, 11)
URL = "https://itunes.apple.com/us/rss/customerreviews/page=%d/id=%s/sortby=mostrecent/json"
LABEL = re.compile(r"explain|explanation|steps|show me how|understand why", re.I)


def entries(path):
    try:
        return json.load(open(path, encoding="utf-8"))["feed"].get("entry", []) or []
    except Exception:
        return []


def download(out):
    for _ in range(6):
        for app in APPS:
            for p in PAGES:
                f = os.path.join(out, "r_%s_%d.json" % (app, p))
                if entries(f):
                    continue
                try:
                    with urllib.request.urlopen(URL % (p, app), timeout=15) as r:
                        open(f, "wb").write(r.read())
                except Exception:
                    pass


def main():
    folder = sys.argv[1] if len(sys.argv) > 1 else tempfile.mkdtemp(prefix="reviews-")
    if len(sys.argv) <= 1:
        download(folder)
    seen, per_app = set(), {}
    for f in sorted(glob.glob(os.path.join(folder, "r_*.json"))):
        app = APPS.get(os.path.basename(f).split("_")[1], "?")
        for e in entries(f):
            rid = e["id"]["label"]
            if rid in seen:
                continue
            seen.add(rid)
            a = per_app.setdefault(app, {"n": 0, "x": 0, "dates": []})
            a["n"] += 1
            a["dates"].append(e["updated"]["label"][:10])
            if LABEL.search(e["content"]["label"] + " " + e["title"]["label"]):
                a["x"] += 1
    tn = sum(a["n"] for a in per_app.values())
    tx = sum(a["x"] for a in per_app.values())
    for app, a in sorted(per_app.items()):
        print("%-13s N=%3d  giai_thich=%3d (%.1f%%)  %s → %s"
              % (app, a["n"], a["x"], 100.0 * a["x"] / a["n"], min(a["dates"]), max(a["dates"])))
    if tn:
        print("Tổng         N=%3d  giai_thich=%3d (%.1f%%)" % (tn, tx, 100.0 * tx / tn))


if __name__ == "__main__":
    main()
