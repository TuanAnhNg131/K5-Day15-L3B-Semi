# Tóm tắt mô phỏng simulate-1@20261128-102624

Do `python run.py simulate` sinh ra — không sửa tay. Chép bảng sang `cost/cost-estimate.md`.

| Persona | Số phiên mô phỏng | Lượt hỏi / phiên | Token vào / phiên | Token ra / phiên | Gọi model / phiên | Gọi công cụ / phiên |
|---|---:|---:|---:|---:|---:|---:|
| on_it | 21 | 1 | 885 | 88 | 0.9 | 4.5 |
| on_deu | 28 | 2 | 1758 | 174 | 1.8 | 9.1 |
| on_don | 1 | 3 | 1968 | 224 | 2.0 | 12.0 |

Tỉ lệ đạt dùng để tính: 22/24 (92%) — lượt run-4@20261128-102307

- Tỉ lệ đạt lấy từ lượt nhóm chọn: eval/run-4.csv (--rate-from).

| Model (giá) | Chi phí / phiên | Chi phí / task thành công | Chi phí / câu hỏi đạt | Chi phí / tháng — thấp (77 người) | Chi phí / tháng — cơ sở (436 người) | Chi phí / tháng — cao (721 người) | Chi phí / người / tháng (cơ sở) |
|---|---:|---:|---:|---:|---:|---:|---:|
| gemini-3.1-flash-lite (vào 0.25 · ra 1.5 $/1M) | $0.00056 (≈ 14 ₫) | $0.00061 (≈ 15 ₫) | $0.00038 (≈ 10 ₫) | $0.2836 (≈ 7.202 ₫) | $1.61 (≈ 40.783 ₫) | $2.66 (≈ 67.441 ₫) | $0.0037 (≈ 94 ₫) |
| gemini-4-hydrogen (vào 1.5 · ra 7.5 $/1M) | $0.0031 (≈ 80 ₫) | $0.0034 (≈ 87 ₫) | $0.0021 (≈ 54 ₫) | $1.59 (≈ 40.458 ₫) | $9.02 (≈ 229.087 ₫) | $14.91 (≈ 378.833 ₫) | $0.0207 (≈ 525 ₫) |

- Chi phí / task thành công = chi phí / phiên ÷ tỉ lệ đạt. Chi phí / câu hỏi đạt = chi phí / phiên ÷ số lượt hỏi trung bình mỗi phiên (1.6) ÷ tỉ lệ đạt — tỉ lệ đạt đo theo từng câu thử.
- Token đo trên model: gemini-3.5-flash-lite. Giá tính theo từng model trong bảng — model khác bộ tách token thì số token thật có thể lệch; ghi rõ "đo trên model X, tính giá model Y" trong cost/cost-estimate.md.
- Phiên lỗi (không tính vào trung bình): 0/50.
- Tỷ giá: 1 USD = 25.400 ₫ (Tỉ giá tham khảo Vietcombank ~25.400 VND/USD (tự ước tính quy đổi hiển thị)).
