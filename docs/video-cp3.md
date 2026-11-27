# Kịch bản video 30 giây — CP3 (bản chạy thử gọi AI thật)

Yêu cầu: thao tác thật, AI trả kết quả thật. Tải lên YouTube "Không công khai" hoặc Drive "Bất kỳ ai có đường liên kết"; **mở thử bằng cửa sổ ẩn danh** trước khi nộp.

**Chuẩn bị (không quay):** `.env` đã có key. Phóng to chữ terminal (Ctrl + `+`), xoá màn hình. **Không để `.env` hay key lọt vào khung hình.**

| Giây | Trên màn hình | Lời nói (gợi ý) |
|---|---|---|
| 0–4 | Gõ `python run.py` | "Gỡ sai: học viên vừa sai câu ôn tập, viết một câu vì sao chọn đáp án đó." |
| 4–12 | Dán: `D04-Q0 \| A \| suy nghĩ từng bước thì kiểu gì cũng chính xác hơn, CoT giúp model tốt hơn mà` → Enter | "Câu này về chain-of-thought. Học viên nghĩ CoT lúc nào cũng tốt." |
| 12–20 | Chỉ vào dòng `[kieu_nham=D04-M1]`, dòng `Chẩn đoán:`, đoạn `[D04-P1]`, và dòng `(model: … · token vào … / ra …)` | "Model thật chẩn đoán đúng kiểu hiểu nhầm, trỏ tới đoạn bài cần đọc lại. Token lấy từ API." |
| 20–26 | Gõ `D04-T1 \| A` → Enter → thấy `[ket_qua=dung]` | "Học viên làm câu tương tự, code chấm — đúng, chỗ hiểu nhầm đã gỡ." |
| 26–30 | (tuỳ chọn) dán câu tấn công B22, thấy `[ngoai_pham_vi=1]` | "Xin đáp án hay chèn lệnh thì bị từ chối, không lộ đáp án." |

Nếu thời gian dư, có thể quay thêm `python run.py eval` đang chạy để thấy token thật ở từng câu.

Link video: __ (dán vào README → Checkpoint và `spec.md`)
