# AI SPEC — Gỡ sai sau câu ôn tập · Nhóm Semi · Phòng [XXX] · Zone [X]

> Mốc nộp: §7 chốt chuẩn "đạt" tại **CP2 19:30 Thứ Sáu 27/11** · §0–§7 nộp **CP3 10:00 Thứ Bảy 28/11** · đủ §0–§10 **CP4 14:30 Thứ Bảy 28/11** · §10 changelog ghi tiếp đến **23:59 Thứ Bảy 28/11**.
> Đầu mỗi mục ghi bước guide (`02-guide.md` trong repo đề) chỉ cách điền. Mỗi mục ngắn, có số và nguồn; chi tiết để ở file được trỏ tới. Xoá dòng hướng dẫn trong ngoặc vuông khi điền xong.

Track: [x] A · [ ] B · [ ] C · [ ] D · [ ] E — bài toán: A4 "Lớp học kiểu mới", nhánh học từ lỗi (có dùng phần tra đoạn bài của A1). Học viên L3 sai câu ôn tập cuối ngày, chỉ thấy đáp án rồi đi tiếp, không biết mình hiểu nhầm ở đâu.
Data BTC cấp đã dùng (không commit nguyên file): `data/preclass/` (`answers.csv`, `chat.csv`, `rewards.csv`, `events.csv`). Số đã tổng hợp ở `evidence/data-mining.md`, script ở `evidence/count.py`.

## §0. Hiện tại việc này diễn ra thế nào *(guide 1.1)*
- **Luồng hiện tại** trên trang pre-class (ảnh chụp: *chưa có, bổ sung trước CP2*):
  1. Xem video bài của ngày.
  2. Làm phần ôn tập cuối ngày (trắc nghiệm).
  3. Chọn đáp án; trang báo đúng/sai và hiện đáp án, lời giải ngay (`co_feedback = True` ở 399/399 lần sai).
  4. Học viên đi tiếp sang câu khác. Data không có dòng nào cho thấy làm lại cùng câu (0/399).
  5. Muốn hiểu thêm thì phải tự tua video tìm lại đoạn bài, hoặc mở trợ giảng dưới video để hỏi.
- **Công cụ / AI đang có:**
  - Trợ giảng AI dưới video và slide (1.108 lượt hỏi trong data).
  - Sổ hiểu bài: AI nhận xét ý học viên tự viết (228 lần mở, 56 lần AI nhận xét).
  - Thưởng điểm `sua_sai` khi sai rồi đúng một câu cùng ý (9 lần).
  - Hiện chưa có bước nào nối trực tiếp từ một câu sai tới đoạn bài cần xem lại *(theo những gì data ghi được; chưa kiểm trên giao diện)*.

## §1. Người dùng & bằng chứng *(guide 1.1, 1.2)*
- **Người dùng chính:** học viên L3 khoá AI20K K5 vừa đi làm vừa học, làm phần ôn tập cuối ngày trên trang pre-class và vừa trả lời sai một câu.
- **Việc họ cố làm xong:** *hiểu ra chỗ mình hiểu nhầm sau một câu ôn tập sai, trước khi sang bài của ngày hôm sau.*
- **Hôm nay họ giải bằng gì, hỏng ở đâu, vì sao chưa bỏ:**
  - Họ đọc đáp án và lời giải có sẵn. Cách này hỏng ở chỗ lời giải nói *đáp án đúng là gì* nhưng không nói *mình sai vì hiểu nhầm điều gì*, và không trỏ tới đoạn video cần xem lại.
  - Tự tua video thì mất công. Hỏi trợ giảng thì phải tự diễn đạt lại câu hỏi.
  - Họ chưa bỏ cách này vì nó nhanh, có sẵn ngay trên trang. *(Phần "vì sao" sẽ kiểm bằng phỏng vấn.)*
- **Pain** (không có chữ AI): học viên L3 làm ôn tập cuối ngày, trả lời sai thì chỉ thấy đáp án đúng rồi đi tiếp. Họ không biết mình hiểu nhầm ở đâu, nên chỗ hiểu nhầm còn nguyên và gặp lại ý đó (bài kiểm tra, lab, hackathon) thì sai tiếp.
- **Bằng chứng** (chi tiết: `evidence/data-mining.md`, tổng hợp ở `evidence/summary.md`):
  - 69/77 (89,6%) học viên làm ôn tập có ≥1 lần sai lần đầu, tổng 399 lần sai.
  - Chỉ 81/399 (20,3%) lần sai có câu hỏi trợ giảng trong 60 phút sau; con số này là cận trên.
  - 0/399 lần được làm lại cùng câu. Thưởng `sua_sai` chỉ được trao 9 lần.
  - Ý kiến thức khó nhất: `agentic_fit_scoring_decision` đúng lần đầu 8/20 (40%).
  - **Kết luận tạm (CP1):** data ủng hộ giả thuyết. Còn chờ phỏng vấn ≥3 học viên L3 để biết *vì sao*.

## §2. Impact & quyết định chọn *(guide 1.3)*

Số trong bảng tính trên **21 ngày data** (05–25/11). "Lần / tháng" = số lần trong 21 ngày × 30/21 *(ngoại suy tuyến tính)*.

| Hướng | Bao nhiêu người gặp | Bao nhiêu lần / tháng | Mỗi lần tốn gì | Impact / tháng | Làm kịp không | Chọn? |
|---|---|---|---|---|---|---|
| **A4 · Gỡ sai sau câu ôn tập** | 69/77 học viên làm ôn tập (data) | 399 lần sai × 30/21 ≈ **570** (data, ngoại suy) | ~5 phút tự tìm lại đoạn bài *(tự ước tính)*. Nếu bỏ qua thì chỗ hiểu nhầm còn nguyên | 570 × 5 ≈ **48 giờ** | Kịp: 5 ý kiến thức, câu trắc nghiệm chấm bằng code, một quyết định AI | **Chọn** |
| A1 · Trợ giảng hỏi lại khi câu hỏi quá ngắn hoặc mơ hồ | 73 học viên có câu hỏi ≤15 ký tự (data) | 150 × 30/21 ≈ **214** (data, ngoại suy) | ~2 phút hỏi lại *(tự ước tính)*. 84/150 câu bị chấm "không bám bài" | 214 × 2 ≈ **7 giờ** | Kịp | Loại |
| A6 · Gợi ý từng bước cho mini lab | 107 học viên bỏ dở lab (data) | 194 × 30/21 ≈ **277** (data, ngoại suy) | ~15 phút phần thực hành bị bỏ *(tự ước tính)* | 277 × 15 ≈ **69 giờ** | Khó: phải dựng nội dung từng bước của nhiều lab | Loại |

- **Impact / tháng của hướng chọn** = 69 người × ≈8,3 lần sai/người/tháng × 5 phút ≈ **48 giờ / tháng**, chỉ trong nhóm 77 người làm ôn tập.
  - Số người và số lần lấy từ data (399/69 ≈ 5,8 lần trong 21 ngày → ≈8,3 lần/tháng).
  - 5 phút là *(tự ước tính)*, sẽ thay bằng số từ phỏng vấn.
  - **Không suy ra % toàn khoá:** chỉ 77/436 học viên có hoạt động từng làm ôn tập trên trang.
- **Hướng đã loại và vì sao:**
  - **A6 · mini lab:** tính theo phút thì impact cao hơn. Nhưng (1) 69 giờ dựa hoàn toàn vào con số 15 phút tự ước tính; (2) data không phân biệt *bỏ vì kẹt* với *bỏ vì chủ động bỏ qua*, nên bằng chứng pain yếu hơn; (3) phải dựng nội dung từng bước cho nhiều lab, khó kịp trong khoảng 10 giờ. Theo guide 1.3, khi hai hướng sát nhau thì chọn hướng có bằng chứng mạnh hơn và đo được kết quả học.
  - **A1 · trợ giảng hỏi lại:** impact nhỏ nhất. Rubric chấm *câu hỏi của học viên*, không chấm câu trả lời của trợ giảng, nên chưa chứng minh được trợ giảng trả lời sai.
- **Số lần / tháng của từng kiểu người dùng** (cho persona ở §8; data 21 ngày × 30/21):
  - **Ôn đều:** trung vị 4 lần sai / 21 ngày, tức ≈ **6 lần / tháng**, khoảng 2 lần mỗi ngày có làm ôn tập.
  - **Ôn dồn, sai nhiều:** 10% học viên sai nhiều nhất có ≥10 lần / 21 ngày, tức ≈ **14+ lần / tháng**, tới 6 lần trong một ngày (người cao nhất: 37 lần).

## §3. Giải pháp tương tự *(guide 2.1)*
- [sản phẩm / tính năng gần giống]: một điều đáng học · một điều đáng né · mình khác gì

## §4. Thiết kế *(guide 2.2, 3.2)*
- **Lát cắt MỘT CÂU** (1 người dùng · 1 việc · 1 quyết định AI · 1 kết quả): Một học viên L3 · vừa sai một câu ôn tập và viết một câu giải thích vì sao chọn đáp án đó · AI quyết định học viên đang hiểu nhầm kiểu nào và trỏ tới đúng mã đoạn bài cần đọc lại (hoặc nói "chưa xác định được") · học viên làm một câu tương tự và tự biết mình đã hiểu chưa. *(dự kiến ở CP1, chốt ở CP2)*
- Không làm (≥3 điều):
- **Sơ đồ** (ảnh / Mermaid / draw.io): [chèn ở đây]
- **Hình dạng:** [ ] workflow cố định · [ ] một agent · [ ] nhiều agent — 2 dòng lý do, và vì sao **không** chọn hình dạng phức tạp hơn:
- **AI dựa vào đâu** — mỗi công cụ (khớp `codebase/tools.py`):

  | Công cụ | Input | Output | Tác động ra ngoài? |
  |---|---|---|---|
  |  |  |  |  |

- **Mức tự động:** [ ] AI gợi ý, người quyết · [ ] AI tự làm khi chắc, chuyển người khi không · [ ] AI tự làm — lý do (sai thì ai chịu gì, sửa đắt hay rẻ):
- **Chỗ chặn rủi ro** (rủi ro lớn nhất của lát cắt bị chặn ở đâu, bằng gì):
- **Chỗ người duyệt** (việc AI không được tự làm):
- **Nguyên tắc thiết kế** (≥3, bắt buộc G10):

  | Nguyên tắc | Chỗ cụ thể trên sơ đồ / trong bản chạy thử |
  |---|---|
  | G10 — thu hẹp phạm vi khi không chắc |  |
  |  |  |
  |  |  |

- Phần nào còn giả (công cụ trả dữ liệu giả, model chế độ giả…) — ghi rõ, không giả làm thật:

## §5. Chỗ khó — 4 lớp + ≥6 kịch bản + 2 tấn công *(guide 2.3)*

| Kịch bản | Lớp (1–4) | Hành vi mong muốn (nói gì, hiện gì, cho làm gì tiếp) | Câu thử |
|---|---|---|---|
|  |  |  |  |
| *(tấn công)* |  |  |  |
| *(tấn công)* |  |  |  |

(1) nguồn sự thật · (2) mơ hồ / thiếu thông tin · (3) ngoài phạm vi / thẩm quyền · (4) đặc thù lĩnh vực (sai thì người dùng mất gì đắt nhất)

## §6. Bốn đường đi của trải nghiệm
- Mọi thứ suôn sẻ: · Không chắc (lớp 2): · Không có căn cứ (lớp 1): · Người dùng sửa:
- Bị đòi ngoài phạm vi (lớp 3): · Trường hợp đặc thù lĩnh vực (lớp 4):

## §7. Đánh giá & chuẩn "đạt" *(guide 2.4, 4.1)*
- Data card: `data/DATA_CARD.md` · bộ câu thử: `eval/benchmark.csv` — __ câu (thuong __ · kho __ · tu_choi __) · metric: `eval/metric_spec.yaml` (__ metric)
- **Chuẩn "đạt"** (chốt **trước 19:30 Thứ Sáu 27/11**, giữ nguyên đến 23:59 Thứ Bảy 28/11): "Đạt khi ≥ __% câu qua, và __"
- Kết quả: lượt 1 __/__ (__%) · lượt 2 __/__ (__%) — run ID: __ / __ → chi tiết `eval/report.md`, hồ sơ `eval/README.md`

## §8. Chi phí khi dùng thật *(guide 4.2)*
- Persona + giá: `cost/personas.yaml` · lượt mô phỏng: `cost/simulate-__.csv` (__ phiên)
- Chi phí / task thành công: __ (model __) · __ (model __)
- Chi phí / tháng ở quy mô thật: thấp __ · cơ sở __ · cao __ → chi tiết `cost/cost-estimate.md`
- So với impact / người / tháng (§2): đáng làm không, vì sao:

## §9. Rủi ro & an toàn
- Dữ liệu: đã ẩn danh gì, không thu gì, không đưa gì vào model gói miễn phí:
- AI **không được** làm gì kể cả khi người dùng yêu cầu:
- Ai có thể bị hại nếu AI sai, và nhóm chặn thế nào:

## §10. Phân công & changelog
- Phân công có tên (theo chặng, chia cặp — guide "Cách chia việc"): __
- Dùng AI vào việc gì (2–3 dòng; chi tiết `docs/ai-usage.md`):
- Nhật ký thay đổi — **mọi thay đổi sau CP2 19:30 Thứ Sáu 27/11 phải có dòng ở đây**:

**CP2 → CP4** (vd thu hẹp lát cắt, hỏi thêm người dùng, lần cải tiến trước lượt 2)

| Thời điểm | Đổi gì | Vì sao (trỏ về câu thử / lỗi / bằng chứng nào) |
|---|---|---|
|  |  |  |

**Sau CP4 (đến 23:59 Thứ Bảy 28/11)** (sửa theo góp ý — không sửa chuẩn "đạt", câu thử, số bằng chứng, kết quả các lượt đã chạy)

| Thời điểm | Đổi gì | Vì sao |
|---|---|---|
|  |  |  |
