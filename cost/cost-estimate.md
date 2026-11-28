# Chi phí khi dùng thật

> Điền ở guide bước 4.2, nộp ở CP4 14:30 Thứ Bảy 28/11. Ôn lại: ngày 13, ngày 1, ngày 14 · lab ngày 13, lab ngày 14. Chấm ở rubric R6.
> Số **không điền tay**: chép nguyên bảng từ `cost/simulate-1-summary.md` (chạy thật bằng `python run.py simulate --wait 4 --rate-from eval/run-4.csv`).
> Lúc build dùng gói miễn phí vẫn tính theo **giá gói trả phí** — đây là chi phí cho lúc đưa vào dùng thật.

## 1. Đầu vào

- **Persona** (`cost/personas.yaml`): 3 kiểu, tổng `share = 1.0`:
  - `on_it` (40%): 3 phiên/tháng, 1 lượt/phiên *(nhóm sai dưới trung vị từ data 21 ngày × 30/21; share tự ước tính)*.
  - `on_deu` (50%): 6 phiên/tháng, 2 lượt/phiên *(trung vị 4 lần sai/21 ngày ≈ 6 lần/tháng, ~2 lần/ngày có ôn tập — `spec.md` §2; share tự ước tính)*.
  - `on_don` (10%): 14 phiên/tháng, 3 lượt/phiên *(top 10% sai nhiều nhất ≥10 lần/21 ngày ≈ 14+ lần/tháng — `spec.md` §2; 3 lượt/phiên tự ước tính)*.
- **Số người dùng thật** 3 kịch bản: thấp **77** (học viên đã làm ôn tập) · cơ sở **436** (học viên có hoạt động) · cao **721** (tài khoản lớp L3). Nguồn: `data/preclass` (`evidence/data-mining.md`, 05–25/11/2026).
- **Giá** 2 mức model (USD / 1M token, từ bảng giá repo đề — `https://ai.google.dev/gemini-api/docs/pricing`, xem 25/11/2026):
  - `gemini-3.1-flash-lite`: vào `$0.25` · ra `$1.50`
  - `gemini-4-hydrogen`: vào `$1.50` · ra `$7.50`
- **Tỉ lệ đạt** dùng để tính: **22/24 (92%)** — lượt `run-4@20261128-102307` (`eval/run-4.csv`, `--rate-from`).
- **Đo token trên model `gemini-3.5-flash-lite`**, tính giá theo hai mức `gemini-3.1-flash-lite` và `gemini-4-hydrogen`. *(Model khác bộ tách token thì số token thật có thể lệch nhẹ.)*

## 2. Kết quả mô phỏng

Lượt mô phỏng: `cost/simulate-1.csv` · run ID `simulate-1@20261128-102624` · **50 phiên** (0/50 lỗi) · seed `42` · tỷ giá tham khảo 1 USD = 25.400 ₫ *(tự ước tính)*.

| Persona | Số phiên mô phỏng | Lượt hỏi / phiên | Token vào / phiên | Token ra / phiên | Gọi model / phiên | Gọi công cụ / phiên |
|---|---:|---:|---:|---:|---:|---:|
| `on_it` | 21 | 1 | 885 | 88 | 0.9 | 4.5 |
| `on_deu` | 28 | 2 | 1758 | 174 | 1.8 | 9.1 |
| `on_don` | 1 | 3 | 1968 | 224 | 2.0 | 12.0 |

| Model (giá) | Chi phí / phiên | Chi phí / task thành công | Chi phí / câu hỏi đạt | / tháng — thấp (77 người) | / tháng — cơ sở (436 người) | / tháng — cao (721 người) | / người / tháng (cơ sở) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `gemini-3.1-flash-lite` (0.25 / 1.50 $/1M) | $0.00056 (≈ 14 ₫) | **$0.00061 (≈ 15 ₫)** | $0.00038 (≈ 10 ₫) | $0.2836 (≈ 7.202 ₫) | **$1.61 (≈ 40.783 ₫)** | $2.66 (≈ 67.441 ₫) | **$0.0037 (≈ 94 ₫)** |
| `gemini-4-hydrogen` (1.50 / 7.50 $/1M) | $0.0031 (≈ 80 ₫) | **$0.0034 (≈ 87 ₫)** | $0.0021 (≈ 54 ₫) | $1.59 (≈ 40.458 ₫) | **$9.02 (≈ 229.087 ₫)** | $14.91 (≈ 378.833 ₫) | **$0.0207 (≈ 525 ₫)** |

Chi phí / task thành công = chi phí trung bình mỗi phiên ÷ tỉ lệ đạt (92%) — **không coi như đạt 100%**.

## 3. So với impact

- **Impact / người / tháng (`spec.md` §2):** mỗi học viên làm ôn tập sai trung bình ≈8,3 lần/tháng × ~5 phút tự tìm lại đoạn bài *(tự ước tính)* ≈ **41,5 phút / người / tháng** (toàn nhóm 77 người ≈ **48 giờ / tháng**), chưa tính việc gỡ được hiểu nhầm trước khi làm bài kiểm tra / lab.
- **Chi phí / người / tháng (cơ sở):** **~94 ₫ ($0.0037)** với `gemini-3.1-flash-lite` hoặc **~525 ₫ ($0.0207)** với `gemini-4-hydrogen`. Kể cả ở quy mô cao nhất (toàn bộ 721 tài khoản lớp L3), tổng tiền API chỉ **$2.66/tháng (≈ 67.441 ₫)** với model nhẹ hoặc **$14.91/tháng (≈ 378.833 ₫)** với model mạnh.
- **Kết luận một dòng — đáng làm không:** **Rất đáng làm** — chi phí API gần như không đáng kể (~94–525 ₫/học viên/tháng) so với ~41,5 phút/người/tháng tiết kiệm được; chi phí thật cần cân nhắc nằm ở giờ công TA duyệt ngân hàng câu hỏi (`gosai_bank.json`), không phải tiền model.

## 4. Độ nhạy & chi phí ngoài model

- **Cắt ngữ cảnh prompt (đã làm ở CP4):** bỏ toàn văn đoạn bài khỏi prompt giúp giảm ~25% token vào (~1.160 → ~863) và chuyển sang `flash-lite` giảm ~90% token ra (~888 → ~86), kéo chi phí xuống ~6× so với model mạnh.
- **Chi phí ngoài model:** hosting web nhỏ (Render/VPS ~$0–7/tháng) và ~2–3 giờ công TA duyệt bộ câu hỏi + kiểu hiểu nhầm cho mỗi 5 ý kiến thức *(tự ước tính)*.
