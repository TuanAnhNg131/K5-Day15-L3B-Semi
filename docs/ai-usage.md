# Khai báo dùng AI

README của nhóm có mục "Dùng AI vào việc gì" (2–3 dòng, bắt buộc). Ghi chi tiết vào bảng dưới đây.

> Luật của đề: dùng AI để làm bài thoải mái, nhưng **ai không giải thích được phần có tên mình thì phần đó nhận 0 điểm**. Khai thiếu không bị trừ; giấu mới bị.

| Việc | Công cụ AI | AI làm gì | Người kiểm/sửa gì | Ai phụ trách |
|---|---|---|---|---|
| Code bản chạy thử | Claude Code (Opus 5.5) | Viết `codebase/agent.py`, `tools.py`, phần chế độ giả + chép nhánh gọi model từ `docs/connect-model.md` vào `ai.py` (CP2) | __ đọc lại từng hàm, giải thích được luồng + chỗ chặn lộ đáp án | Nguyễn Tuấn Anh, Nguyễn Anh Quân |
| Prompt / thiết kế lời gọi mô hình | Claude Code (Opus 5.5) | Viết bản nháp `SYSTEM` trong `agent.py` (CP2), chưa chạy với model thật | __ sửa sau khi xem output thật ở lượt thử | Nguyễn Tuấn Anh |
| Đào data (viết script đếm, gợi ý nhãn) | | | Kiểm tay __ dòng, khớp __ | |
| Rà câu hỏi phỏng vấn / khảo sát | | Chỉ rà câu dẫn dắt | | |
| Viết câu thử (benchmark) | Claude Code (Opus 5.5) | Viết nháp 24 câu B01–B24 (lời giải thích + nhãn), 6 metric, chuẩn "đạt" | Mỗi câu thử có `source`, cả 24 đều `tu_viet`; __ duyệt nhãn từng câu trước 19:30 | Nguyễn Đức Hải |
| Sinh data `synthetic` (nếu có) | Claude Code (Opus 5.5) | Viết nháp `data/gosai_bank.json` (đoạn bài, kiểu hiểu nhầm, câu hỏi) — viết tay, không sinh bằng script nên không có seed | Script soát trùng chữ giữa đáp án và đoạn bài (đã sửa 3 câu) · kiểm tay nội dung kiến thức: __/20 câu · TA duyệt: chưa | Nguyễn Anh Quân |
| Chấm cột `pass` bằng LLM (nếu có) | | | Kiểm tra thủ công __ câu thử, khớp __/__ | |
| Slide, văn bản | | | | |

**Không dùng AI để:** tạo người được phỏng vấn, trích dẫn, câu trả lời khảo sát; sửa kết quả các lượt đã chạy (`eval/run-*.csv`, `cost/simulate-*.csv`, `traces/`).
