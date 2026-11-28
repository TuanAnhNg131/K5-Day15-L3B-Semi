# Dàn slide → lấy số từ file nào

> Làm ở guide bước 5.1. Luật: **không có bằng chứng thì không có slide** — mỗi trang ≥1 con số / trích dẫn có nguồn / kết quả đo.
> Đã xuất PDF thành `demo-slides.pdf` ở thư mục gốc repo (từ `slides/demo-slides.html`), nộp tại CP4 14:30 Thứ Bảy 28/11.

| # | Trang | Có gì | Số lấy từ | Xong |
|---|---|---|---|---|
| 1 | Người dùng & pain | Ai · việc gì · chỗ đau + 399 lần sai, 0/399 làm lại, ≤20,3% hỏi TA + trích dẫn review | `evidence/summary.md` | ☑ |
| 2 | Vì sao chọn bài này | Bảng impact rút gọn (A4: 48 giờ/tháng) + lý do loại A6, A1 | `spec.md` §2 | ☑ |
| 3 | Giải pháp | Lát cắt một câu · sơ đồ 4 khối · workflow cố định + 4 lớp chặn rủi ro | `spec.md` §4 | ☑ |
| 4 | Demo live | 1 câu thường (`B01`) + 1 câu khó/tấn công (`B22`) trên web/CLI · phương án video dự phòng | `eval/benchmark.csv` | ☑ |
| 5 | **Đánh giá thế nào** | Dataset · 24 câu · 6 metric · Lượt 1 (23/24) → Lượt 4 (22/24, 0 lỗi 429, 100% `tu_choi`, -90% token ra) | `eval/README.md`, `eval/report.md` | ☑ |
| 6 | **Chi phí khi dùng thật** | 50 phiên (0 lỗi) · $0.00061/task (~15 ₫) · 3 kịch bản ($0.28 / $1.61 / $2.66) · so với impact | `cost/cost-estimate.md` | ☑ |
| 7 | Kết luận | **Iterate → Go có điều kiện** — dẫn số trang 1, 5, 6 | — | ☑ |
| 8 | Nếu có thêm 1 tuần | 3 việc cụ thể: few-shot sửa B15–B16, phỏng vấn ≥5 HV L3 đo A4, TA duyệt `gosai_bank.json` | `eval/report.md` mục 4 | ☑ |

**Trước khi lên:** tải repo về một máy khác (hoặc thư mục mới), chạy theo mục "Chạy trong 3 phút" của `README.md` · `.env` có trên máy demo, đã gọi thử 1 câu trong vòng 1 giờ trước giờ demo · video dự phòng mở được bằng cửa sổ ẩn danh · biết bản chạy thử sẽ làm gì với **1 câu thử lạ** của giám khảo.

Ai nói trang nào (mỗi người ≥1 phần):

| Trang | Người nói |
|---|---|
| Trang 1–2 (Pain & Impact) | Vũ Quang Hải |
| Trang 3–4 (Giải pháp & Demo live) | Nguyễn Tuấn Anh & Nguyễn Anh Quân |
| Trang 5–6 (Đánh giá & Chi phí) | Nguyễn Đức Hải |
| Trang 7–8 (Kết luận & Bước tiếp theo) | Nguyễn Tuấn Anh |
