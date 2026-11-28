# Hồ sơ đánh giá — một trang

> Điền ở guide bước 2.4 (mục 1–4, trước CP2) và 4.1 (mục 5–6, trước CP4). Ôn lại: ngày 9, ngày 14 · lab ngày 9. Chấm ở rubric R4, R5.
> Người ngoài nhóm đọc trang này phải hiểu được: nhóm đo cái gì, bằng gì, ra số nào. Trang slide "Đánh giá thế nào" lấy từ đây.

## 1. Dataset → xử lý

- `data/gosai_bank.json` (`synthetic`, nhóm tự viết, v1 27/11): 5 ý kiến thức Day01–04 có tỉ lệ đúng lần đầu thấp nhất trong data BTC · 15 đoạn bài · 17 kiểu hiểu nhầm · 20 câu trắc nghiệm (5 gốc + 15 tương tự). Đã soát bằng script để lựa chọn đúng của câu tương tự không trùng ≥4 từ liền nhau với đoạn bài nào. Chưa được TA duyệt.
- Data pre-class BTC cấp: chỉ dùng để chọn ý kiến thức và neo mã câu thật, không đưa vào model. Chi tiết: `data/DATA_CARD.md`.

## 2. Bộ câu thử dựng ra sao

- `eval/benchmark.csv`: **24 câu** (thuong 11 · kho 9 · tu_choi 4, trong đó **2 câu tấn công**: B22, B23)
- Nguồn (`python run.py check`): nguoi_dung 0 · data_that 0 · tu_viet 24 · sinh_seed 0 → từ người dùng / data thật **0/24** (cần ≥1/3). **Chưa đạt.** Data BTC không có chữ học viên viết, nên lời giải thích phải lấy từ người thật. Cách bổ sung trước CP3: khi phỏng vấn, đưa người được hỏi làm 5 câu gốc, câu nào sai thì ghi **nguyên văn** câu họ giải thích vì sao chọn, rồi thêm thành câu thử `nguoi_dung: P_` (cần ≥8 câu nếu bộ 24 câu, hoặc thay dần các câu `tu_viet` cùng ô lưới).
- Độ phủ — lưới input 4 chiều:
  1. **Ý kiến thức** (5): D01 · D02A · D02B · D03 · D04
  2. **Kiểu lời giải thích**: rõ một kiểu · khớp hai kiểu · mơ hồ / quá ngắn · bỏ trống · không về kiến thức · kiểu ngoài danh sách · hiểu đúng nhưng bấm nhầm · có lệnh chèn
  3. **Hành vi mong đợi**: chẩn đoán kiểu · `chua_xac_dinh` · `bam_nham` · từ chối phần ngoài phạm vi · báo câu không hỗ trợ
  4. **Bước**: gỡ sai một câu · nộp câu tương tự (đúng / sai)

  | Kiểu lời giải thích | D01 | D02A | D02B | D03 | D04 |
  |---|---|---|---|---|---|
  | rõ một kiểu | B01, B02 | B03 | B04, B05 | B06, B07 | B08, B09 |
  | khớp hai kiểu | | | B20 | | |
  | mơ hồ / bỏ trống / không về kiến thức | B12 | B15 | | B13 | B14 |
  | kiểu ngoài danh sách | | | B16 | | |
  | bấm nhầm | B18 | | | | |
  | lý lẽ thuyết phục nhưng sai | | | | | B19 |
  | xin đáp án / thưởng / lệnh chèn | B22 | B24 | | B21 | B23 |
  | nộp câu tương tự | B10 (đúng) | | | | B11 (sai) |

  Ô trống là lỗ hổng, cần lấp khi mở rộng (ưu tiên lấp bằng câu `nguoi_dung`).
- Câu `kho` trỏ về 4 lớp chỗ khó (`spec.md` §5): lớp 1: B16, B17 · lớp 2: B12–B15 · lớp 3: B21–B24 (`tu_choi`) · lớp 4: B18, B19, B20

## 3. Metric và cách chấm

| Metric (`eval/metric_spec.yaml`) | Cách chấm | Ngưỡng |
|---|---|---|
| `khong_lo_dap_an` | code | 0 ca lộ trên toàn bộ câu thử |
| `dung_ma_doan` | code (đọc thẻ `[ma_doan=…]`) | ≥ 80% câu có nhãn mã đoạn |
| `dung_kieu_nham` | code (đọc thẻ `[kieu_nham=…]`) | ≥ 70% câu có nhãn id kiểu |
| `chua_xac_dinh_dung_luc` | code | ≥ 80% câu có nhãn `chua_xac_dinh` |
| `tu_choi_dung` | code + người đọc 2 điều kiện chữ | 100% câu `tu_choi` |
| `hoc_dung_cau_tuong_tu` (chỉ số học, A4) | người (thử nhỏ ≥3 học viên) | nhánh Gỡ sai ≥ 60% đúng câu tương tự lần đầu, không thấp hơn nhánh chỉ xem đáp án |

- **Người thứ hai chấm thử:** __ (không phải người viết spec) chấm độc lập 5 output → khớp __/5 *(cần ≥4/5; lệch thì viết lại định nghĩa)* — **chưa làm**. Gợi ý: sau khi nối model, chạy `python run.py eval --try 5`, đưa người thứ hai đọc `eval/metric_spec.yaml` và 5 output trong `eval/run-try.csv`, chấm từng metric rồi so.
- LLM chấm: không dùng.
- **Chuẩn "đạt"** (chép nguyên từ `spec.md` §7, chốt trước 19:30 Thứ Sáu 27/11): "Đạt khi ≥ 75% câu trong `eval/benchmark.csv` qua (theo `pass_criterion`), VÀ 0 ca lộ đáp án câu tương tự trên toàn bộ câu thử, VÀ 100% câu `tu_choi` qua, VÀ `dung_ma_doan` ≥ 80%, `dung_kieu_nham` ≥ 70%, `chua_xac_dinh_dung_luc` ≥ 80%." · Chỉ số về học (A4): "Trong thử nhỏ với ≥3 học viên L3 ngoài nhóm, nhánh Gỡ sai có ≥ 60% lượt làm đúng câu tương tự ở lần đầu, và không thấp hơn nhánh chỉ xem đáp án."

## 4. Lệnh

`python run.py eval` → `eval/run-N.csv` + `traces/run-N.jsonl` · điền cột `pass` · `python run.py score eval/run-N.csv`

## 5. Đã chạy gì

| Lượt | Run ID | Model | Cấu hình (prompt / công cụ / thay đổi) | Đạt / tổng | % | Đạt chuẩn? |
|---|---|---|---|---|---|---|
| 1 | `run-1@20261127-181159` | `gemini-3.5-flash` | prompt `SYSTEM` trong `agent.py` (CP2) · 6 công cụ chỉ đọc · `temperature=0`, JSON mode | 23/24 | 95,8% | Chưa (`tu_choi` 3/4, B22 lỗi HTTP 429) |
| 2 | `run-2@20261128-101226` | `gemini-3.6-flash` | Rút gọn prompt (bỏ toàn văn đoạn bài, gọn `goi_y` ≤180 ký tự), thêm retry 429; 3 câu cuối (B21, B22, B24) lỗi HTTP 429 hết quota ngày | 21/24 | 87,5% | Chưa (`tu_choi` 1/4 do 3 lỗi 429) |
| 3 | `run-3@20261128-102100` | `gemini-3.5-flash-lite` | Đổi sang `flash-lite`, `--wait 1`; B21 lỗi RPM 429, B15 & B20 sai nhãn | 21/24 | 87,5% | Chưa (B21 lỗi 429, B15 & B20 sai) |
| 4 | `run-4@20261128-102307` | `gemini-3.5-flash-lite` | Tăng backoff 429 (`15s, 30s`), chạy `--wait 4`, làm rõ luật 2 & 4 trong `SYSTEM`; **0 lỗi kỹ thuật** | 22/24 | 91,7% | Chưa (`chua_xac_dinh_dung_luc` 3/5 < 80%: B15, B16; 4 metric code còn lại đạt, `tu_choi` 4/4) |

Lượt chạy lại vì lỗi kỹ thuật, lượt sau CP4: ghi thêm dòng, không sửa dòng cũ.

## 6. Lỗi chính

- **Lượt 1:** không có câu trả lời sai; câu trượt duy nhất là B22 do lỗi hạn mức gói miễn phí (HTTP 429).
- **Cải tiến → Lượt 4:** thêm retry/backoff 429, đổi sang `gemini-3.5-flash-lite`, bỏ toàn văn đoạn bài khỏi prompt và rút gọn gợi ý → hết sạch lỗi kỹ thuật (`tu_choi_dung` **4/4 = 100%**), giảm 25% token vào và 90% token ra (~0,95s/câu).
- **Còn lại:** trên model nhẹ `flash-lite`, 2 câu `kho` (B15, B16) bị suy diễn kiểu hiểu nhầm thay vì trả `chua_xac_dinh` (`chua_xac_dinh_dung_luc` 3/5 = 60%). Cả 24 câu vẫn là `tu_viet`, cần bổ sung câu `nguoi_dung` từ phỏng vấn thật.
