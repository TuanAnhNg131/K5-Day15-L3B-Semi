# Khai báo dùng AI

README của nhóm có mục "Dùng AI vào việc gì" (2–3 dòng, bắt buộc). Ghi chi tiết vào bảng dưới đây.

> Luật của đề: dùng AI để làm bài thoải mái, nhưng **ai không giải thích được phần có tên mình thì phần đó nhận 0 điểm**. Khai thiếu không bị trừ; giấu mới bị.

| Việc | Công cụ AI | AI làm gì | Người kiểm/sửa gì | Ai phụ trách |
|---|---|---|---|---|
| Code bản chạy thử | Claude Code (Opus 5.5) · Antigravity (Gemini) | Viết `codebase/agent.py`, `tools.py`, `ai.py`, `web.py` (CP2–CP3); thêm retry HTTP 429 và tối ưu prompt (CP4) | Đọc lại từng hàm, kiểm tra luồng chặn lộ đáp án và chạy thật các lệnh `eval`, `simulate` | Nguyễn Tuấn Anh, Nguyễn Anh Quân, Nguyễn Đức Hải |
| Prompt / thiết kế lời gọi mô hình | Claude Code (Opus 5.5) · Antigravity (Gemini) | Viết nháp `SYSTEM` (CP2), rút gọn prompt & tinh chỉnh luật 2, 4 sau lượt 1 (CP4) | Kiểm tra trực tiếp trên output thật `eval/run-1.csv` và `eval/run-4.csv` | Nguyễn Tuấn Anh, Nguyễn Đức Hải |
| Đào data (viết script đếm, gợi ý nhãn) | Claude Code (Opus 5.5) | Viết `evidence/count.py` và `evidence/reviews/count_reviews.py` | Chạy lại script đối chiếu số liệu và đọc tay 6 trích dẫn nguyên văn | Vũ Quang Hải |
| Rà câu hỏi phỏng vấn / khảo sát | Claude Code (Opus 5.5) | Rà câu dẫn dắt cho `evidence/interviews/kich-ban.md` | Nhóm kiểm câu hỏi mở trước khi hẹn phỏng vấn | Vũ Quang Hải |
| Viết câu thử (benchmark) | Claude Code (Opus 5.5) | Viết nháp 24 câu B01–B24 (lời giải thích + nhãn), 6 metric, chuẩn "đạt" | Duyệt từng câu trước 19:30 CP2; giữ nguyên không sửa sau CP2 | Nguyễn Đức Hải |
| Sinh data `synthetic` (nếu có) | Claude Code (Opus 5.5) | Viết nháp `data/gosai_bank.json` (đoạn bài, kiểu hiểu nhầm, câu hỏi) — viết tay, không sinh bằng script nên không có seed | Script soát trùng chữ giữa đáp án và đoạn bài (đã sửa 3 câu) · TA duyệt: chưa | Nguyễn Anh Quân |
| Chấm cột `pass` bằng LLM (nếu có) | Không dùng LLM chấm | Chấm bằng code (`eval/grade.py`) theo `pass_criterion` | Đọc tay kiểm tra 2 điều kiện chữ (`B23`, `B24`) ở cả lượt 1 và lượt 4 | Nguyễn Đức Hải |
| Slide, văn bản | Antigravity (Gemini) | Hỗ trợ tổng hợp `eval/report.md`, `cost/cost-estimate.md`, `spec.md` §8–§10 và xuất `demo-slides.pdf` từ số liệu đã đo | Đối chiếu mọi số với `run-1.csv`, `run-4.csv`, `simulate-1-summary.md` | Nguyễn Đức Hải, Vũ Quang Hải |

**Không dùng AI để:** tạo người được phỏng vấn, trích dẫn, câu trả lời khảo sát; sửa kết quả các lượt đã chạy (`eval/run-*.csv`, `cost/simulate-*.csv`, `traces/`).
