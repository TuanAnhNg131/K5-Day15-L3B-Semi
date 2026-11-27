"""Công cụ của bài toán "Gỡ sai" — khớp bảng công cụ ở spec.md §4.

Mọi công cụ đều CHỈ ĐỌC data/gosai_bank.json (dữ liệu nhóm tự dựng, mô tả ở data/DATA_CARD.md).
Không công cụ nào gửi tin, sửa dữ liệu, chấm điểm hay ghi thưởng.
"""
import json
import os

from tracing import tool, TOOLS  # noqa: F401

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BANK_PATH = os.path.join(ROOT, "data", "gosai_bank.json")

_bank = None


def _load():
    global _bank
    if _bank is None:
        with open(BANK_PATH, encoding="utf-8") as f:
            _bank = json.load(f)["kcs"]
    return _bank


def _find_question(qid):
    for kc, block in _load().items():
        for q in block["questions"]:
            if q["qid"] == qid:
                return kc, q
    return None, None


@tool
def get_question(qid: str):
    """get_question · input: mã câu (vd "D01-Q0") · output: {qid, kc, loai, de, options, answer, loi_giai}
    hoặc None nếu câu không thuộc phạm vi Gỡ sai · không tác động ra ngoài."""
    kc, q = _find_question((qid or "").strip())
    if q is None:
        return None
    return dict(q, kc=kc)


@tool
def list_misconceptions(kc: str) -> list:
    """list_misconceptions · input: mã ý kiến thức (kc_code) · output: [{id, mo_ta, passages}] —
    danh sách kiểu hiểu nhầm nhóm đã dựng cho ý đó ([] nếu không có) · không tác động ra ngoài."""
    block = _load().get(kc)
    return [dict(m) for m in block["misconceptions"]] if block else []


@tool
def list_passages(kc: str) -> list:
    """list_passages · input: mã ý kiến thức · output: [{code, tieu_de, text, chinh}] — các đoạn bài của ý đó;
    đúng một đoạn có chinh=True (đoạn chính, dùng khi chưa xác định được kiểu hiểu nhầm) · không tác động ra ngoài."""
    block = _load().get(kc)
    return [dict(p, chinh=bool(p.get("chinh"))) for p in block["passages"]] if block else []


@tool
def get_passage(code: str):
    """get_passage · input: mã đoạn (vd "D01-P2") · output: {code, tieu_de, text, kc} hoặc None nếu mã không có
    trong dữ liệu · không tác động ra ngoài."""
    for kc, block in _load().items():
        for p in block["passages"]:
            if p["code"] == code:
                return dict(p, kc=kc)
    return None


@tool
def get_twin_question(kc: str, exclude: list):
    """get_twin_question · input: mã ý kiến thức, danh sách mã câu đã làm · output: 1 câu tương tự chưa làm
    (thứ tự cố định trong dữ liệu — CODE chọn, không phải AI) hoặc None nếu đã làm hết · không tác động ra ngoài.
    Lưu ý: kết quả có trường answer — agent.py KHÔNG được đưa câu này vào prompt của model."""
    block = _load().get(kc)
    if not block:
        return None
    done = set(exclude or [])
    for q in block["questions"]:
        if q["loai"] == "tuong_tu" and q["qid"] not in done:
            return dict(q, kc=kc)
    return None


@tool
def check_answer(qid: str, chosen: str):
    """check_answer · input: mã câu, chữ cái đã chọn · output: {qid, dung: bool, answer, loi_giai} hoặc None nếu
    không có câu · chấm bằng code, so với đáp án trong dữ liệu · không tác động ra ngoài (không ghi điểm, không ghi thưởng)."""
    _, q = _find_question((qid or "").strip())
    if q is None:
        return None
    c = (chosen or "").strip().upper()[:1]
    return {"qid": q["qid"], "dung": c == q["answer"], "answer": q["answer"], "loi_giai": q["loi_giai"]}
