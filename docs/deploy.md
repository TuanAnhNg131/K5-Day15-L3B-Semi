# Deploy "Gỡ sai" lên Render (gói miễn phí)

Trang web chỉ dùng thư viện chuẩn của Python, không cần `pip install`. Cấu hình nằm ở `render.yaml`.

## Các bước (~10 phút)

1. **Đẩy code lên GitHub** (repo nhóm): `git push`. Render lấy code thẳng từ repo.
2. Vào https://render.com → đăng nhập bằng GitHub.
3. **New → Blueprint** → chọn repo nhóm → Render đọc `render.yaml` và tạo service `go-sai`.
4. Render hỏi các biến có `sync: false`. Điền:
   - `API_KEY`: key Gemini của nhóm (https://aistudio.google.com/apikey). **Chỉ dán ở đây**, không ghi vào file nào trong repo.
   - `ADMIN_TOKEN`: một chuỗi bí mật bất kỳ (vd 20 ký tự ngẫu nhiên). Dùng để tải dữ liệu thô. Bỏ trống = tắt chức năng tải.
5. Bấm **Apply**. Chờ build xong (~2 phút) → mở link `https://go-sai-xxxx.onrender.com`.
6. Mở link bằng **cửa sổ ẩn danh** để chắc ai cũng vào được.

Cách khác (không dùng Blueprint): **New → Web Service** → chọn repo → Runtime *Python 3* · Build command `python --version` · Start command `python codebase/web.py` · rồi thêm các biến môi trường như trong `render.yaml`.

## Biến môi trường

| Biến | Mặc định | Ý nghĩa |
|---|---|---|
| `MODEL_PROVIDER` / `MODEL_NAME` | `gemini` / `gemini-3.5-flash-lite` | Model dùng để chẩn đoán |
| `API_KEY` | — | Key của nhà cung cấp model (bí mật) |
| `DAILY_AI_LIMIT` | 300 | Tối đa lượt gọi AI mỗi ngày cho cả trang — giữ không cháy hạn mức gói miễn phí |
| `IP_AI_PER_HOUR` | 20 | Tối đa lượt gọi AI mỗi giờ cho một IP — chặn spam |
| `ADMIN_TOKEN` | — | Bật `/api/export.csv?token=…` |
| `DB_PATH` | `data/gosai_runs.sqlite` | File SQLite lưu lượt dùng |

## Cần biết trước khi demo

- **Gói miễn phí của Render ngủ sau 15 phút không có ai vào.** Lần mở đầu tiên sau đó mất ~1 phút. Mở trang trước khi demo vài phút.
- **Ổ đĩa của gói miễn phí không bền:** khi service ngủ, khởi động lại hay deploy lại, file SQLite **bị xoá**. Sau mỗi buổi thử nghiệm với học viên, tải dữ liệu về ngay:
  `https://<link>/api/export.csv?token=<ADMIN_TOKEN>` → lưu vào `validation/` (file có lời giải thích học viên đồng ý chia sẻ — **không commit** nếu chưa đọc lại để chắc không có thông tin cá nhân).
- **Hạn mức Gemini miễn phí** tính theo từng model và có giới hạn lượt/ngày. Hết hạn mức thì trang báo "Hết lượt gọi AI…" và cho học viên bỏ qua để làm thẳng câu tương tự.
- Gói miễn phí Gemini: Google có thể dùng dữ liệu gửi lên để cải thiện model. Trang đã nhắc học viên không nhập tên, email hay thông tin cá nhân.

## Kiểm sau khi deploy

- `https://<link>/healthz` → `{"ok": true}`
- Góc phải trang có nhãn "AI thật · gemini-…" (không phải "chế độ giả").
- Làm một phiên Ôn tập, sai một câu, bấm Gỡ sai → thấy dòng `AI: gemini-… · token vào … / ra …`.
- `https://<link>/api/export.csv` (không token) → 403.
