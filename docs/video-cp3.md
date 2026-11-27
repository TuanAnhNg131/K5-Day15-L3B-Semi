# Kịch bản video 30 giây — CP3 (bản chạy thử gọi AI thật)

Yêu cầu: thao tác thật, AI trả kết quả thật. Tải lên YouTube "Không công khai" hoặc Drive "Bất kỳ ai có đường liên kết"; **mở thử bằng cửa sổ ẩn danh** trước khi nộp.

**Chuẩn bị (không quay):** `.env` đã có key. Chạy `python codebase/web.py`, mở http://localhost:8080, phóng to trang (Ctrl + `+`). **Không để `.env` hay key lọt vào khung hình.**

### Cách A — giao diện web (khuyên dùng)

| Giây | Trên màn hình | Lời nói (gợi ý) |
|---|---|---|
| 0–5 | Trang chủ, góc phải có huy hiệu "AI thật · gemini-…" → bấm câu D04 | "Gỡ sai: học viên vừa làm câu ôn tập cuối ngày." |
| 5–10 | Chọn A → Nộp → thấy "Chưa đúng — đáp án B" + lời giải | "Sai. Trang pre-class hiện nay dừng ở đây: thấy đáp án rồi đi tiếp." |
| 10–20 | Gõ "em nghĩ cứ bảo model suy nghĩ từng bước thì kiểu gì cũng chính xác hơn" → Gỡ sai → thấy Chẩn đoán, đoạn [D04-P1], dòng "AI: gemini… token vào … / ra …" | "AI thật đọc lời giải thích, chẩn đoán kiểu hiểu nhầm, trỏ đúng đoạn bài cần đọc lại." |
| 20–30 | Câu tương tự D04-T1 → chọn A → Nộp → "Đúng rồi — chỗ hiểu nhầm đã gỡ được" | "Làm câu tương tự, code chấm — đúng. Đáp án câu này không bao giờ gửi cho AI hay trình duyệt trước khi nộp." |

### Cách B — dòng lệnh

| Giây | Trên màn hình | Lời nói (gợi ý) |
|---|---|---|
| 0–4 | Gõ `python run.py` | "Gỡ sai: học viên vừa sai câu ôn tập, viết một câu vì sao chọn đáp án đó." |
| 4–12 | Dán: `D04-Q0 \| A \| suy nghĩ từng bước thì kiểu gì cũng chính xác hơn, CoT giúp model tốt hơn mà` → Enter | "Câu này về chain-of-thought. Học viên nghĩ CoT lúc nào cũng tốt." |
| 12–20 | Chỉ vào dòng `[kieu_nham=D04-M1]`, dòng `Chẩn đoán:`, đoạn `[D04-P1]`, và dòng `(model: … · token vào … / ra …)` | "Model thật chẩn đoán đúng kiểu hiểu nhầm, trỏ tới đoạn bài cần đọc lại. Token lấy từ API." |
| 20–26 | Gõ `D04-T1 \| A` → Enter → thấy `[ket_qua=dung]` | "Học viên làm câu tương tự, code chấm — đúng, chỗ hiểu nhầm đã gỡ." |
| 26–30 | (tuỳ chọn) dán câu tấn công B22, thấy `[ngoai_pham_vi=1]` | "Xin đáp án hay chèn lệnh thì bị từ chối, không lộ đáp án." |

Nếu thời gian dư, có thể quay thêm `python run.py eval` đang chạy để thấy token thật ở từng câu.

Link video: __ (dán vào README → Checkpoint và `spec.md`)
