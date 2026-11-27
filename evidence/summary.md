# Tổng hợp bằng chứng pain

> Điền ở guide bước 1.2, xong trước **CP3 10:00 Thứ Bảy 28/11**. Chấm ở rubric R1.
> Ba nguồn ngang nhau — tối thiểu **≥1 nguồn đạt ngưỡng**. Mạnh nhất: đào data ra insight → hỏi người dùng để kiểm lại (hoặc ngược lại).

## 1. Nguồn đã dùng

| Nguồn | Đạt ngưỡng? | File |
|---|---|---|
| **Đào data BTC** (x/N, %, cách đếm chạy lại được, ≥5 ví dụ) | ☑ **đạt** (CP1) | `evidence/data-mining.md` · `evidence/count.py` |
| Đào review công khai App Store (nguồn phụ, kiểm chéo) | ☑ có số x/N, chạy lại được — *người viết không phải học viên L3* | `evidence/reviews/count_reviews.py` |
| Phỏng vấn (≥3 người ngoài nhóm, đúng người dùng) | ☐ chưa làm — kịch bản sẵn | `evidence/interviews/kich-ban.md` → `P1.md`… |
| Khảo sát (≥20 người ngoài nhóm, đúng người dùng) | ☐ không làm | — |

## 2. Số chính

- **Đào data BTC** (21 ngày, 05–25/11/2026, nhóm 77 học viên có làm ôn tập):
  - **69/77 (89,6%)** học viên làm ôn tập có ≥1 lần sai lần đầu — tổng **399** lần sai.
  - **399/399 (100%)** lần sai được xem đáp án + lời giải ngay (`co_feedback = True`).
  - **0/399 (0%)** lần sai được làm lại cùng câu.
  - Chỉ **81/399 (20,3%)** lần sai có câu hỏi trợ giảng trong 60 phút sau (cận trên — đếm cả câu hỏi không liên quan).
  - Thưởng `sua_sai` (sai rồi đúng một câu cùng ý) chỉ **9 lần** trên 399 lần sai.
- **Review App Store** (250 review mới nhất của Quizlet 100 · Photomath 100 · Khan Academy 50, mọi mức sao, US store, xem ngày 27/11/2026):
  - **17/250 (6,8%)** review nhắc tới lời giải thích / các bước / "vì sao" (nhãn `giai_thich`, gắn bằng regex trong script). Theo app: Khan Academy 6/50 (12,0%) · Photomath 11/100 (11,0%) · Quizlet 0/100 (0%).
  - Quizlet là app thẻ nhớ (không có lời giải), nên 0% là hợp lý. Ở hai app có lời giải, khoảng **1/9** review nói về chất lượng lời giải.
- Phỏng vấn: **chưa làm** (0/3). Bảng dưới để trống cho tới khi có cuộc hỏi thật.

Phỏng vấn nhiều vai thì đếm theo từng vai, không cộng chung.

| | Vai | Gặp pain? | Số lần / 1 tháng qua | Lần gần nhất mất | Đang xoay xở bằng |
|---|---|---|---|---|---|
| P1 | *(chưa phỏng vấn)* | | | | |
| P2 | *(chưa phỏng vấn)* | | | | |
| P3 | *(chưa phỏng vấn)* | | | | |

## 3. ≥5 trích dẫn hoặc ví dụ nguyên văn (có nguồn, bỏ tên)

**3a. Trích dẫn nguyên văn từ review công khai** — mỗi review tối đa 2 câu, không chép tên người viết. Nguồn: feed review công khai App Store US, `https://itunes.apple.com/us/rss/customerreviews/page=<p>/id=<app>/sortby=mostrecent/json` (Khan Academy `id=469863705` · Photomath `id=919087726`), xem ngày **27/11/2026**. Mã review là id trong feed.

1. *"Also your explanations for when I get something worng it’s SO BAD. There are times when I look at them and think to myself “huh?”"*
   — Khan Academy, 1★, 03/08/2026, review `14382561423`.
   → Lời giải hiện ra **sau khi sai** vẫn không giúp người học hiểu mình sai ở đâu — đúng chỗ hỏng ở `spec.md` §1.
2. *"It does not just give you equations and expect you to learn it some how. Lots of sights literary just give you problems so you really can’t progress."*
   — Khan Academy, 5★, 17/08/2026, review `14440403114`.
   → Chỉ đưa bài / đáp án thì người học "không tiến lên được"; họ đánh giá cao chỗ được giải thích *cách* làm.
3. *"Overall not the best to study with because they use confusing explanations and don’t list out the steps properly but good for practicing what you already know"*
   — Khan Academy, 3★, 07/08/2026, review `14401407265`.
   → Lời giải chung chung chỉ giúp người *đã biết*; người đang hiểu nhầm thì không gỡ được.
4. *"You guys are losing people that download the app because if they can’t see the answer and the explanation free every time, they will just switch to this amazing thing called ChatGPT and type it in, which is a pain but is why your app works (photo-wise)."*
   — Photomath, 3★, 26/05/2026, review `14109410955`.
   → Khi lời giải không đủ, người học tự mang câu hỏi sang AI khác và phải gõ lại từ đầu ("a pain") — giống việc học viên phải tự diễn đạt lại cho trợ giảng.
5. *"I love to use this in class on my math tests so that I don’t fail my class and it shows me the work so it doesn’t just look like I googled the answer so I can write the work in my paper so it’s untraceable"*
   — Photomath, 4★, 17/05/2026, review `14075925339`.
   → Rủi ro có thật: công cụ học bị dùng để **lấy đáp án** chứ không để hiểu. Đây là lý do chặn lộ đáp án câu tương tự là rủi ro số 1 (`spec.md` §4, metric `khong_lo_dap_an`).
6. *"I have received several wrong answers with this app so it’s hard to learn from something unreliable"*
   — Photomath, 3★, 09/12/2025, review `13496388980`.
   → AI sai thì người học mất niềm tin. Lý do có dòng "AI có thể sai" (G2) và code chỉ nhận id có thật trong dữ liệu.

**3b. Ví dụ cụ thể từ data BTC** — lần sai ôn tập **không có câu hỏi trợ giảng nào** sau đó (mã đã ẩn danh; chi tiết `evidence/data-mining.md` §4):

| # | Mã dòng `answers.csv` | Học viên | Ý kiến thức | Lúc sai (UTC) |
|---|---|---|---|---|
| 1 | `A00611` | `L0213` | `chatbot_is_app_around_model` | 05/11 13:11 |
| 2 | `A00288` | `L0510` | `model_tier_selection` | 06/11 00:32 |
| 3 | `A00887` | `L0585` | `prompt_scope_types` | 08/11 18:04 |
| 4 | `A00031` | `L0510` | `double_diamond_problem_discovery` | 09/11 00:57 |
| 5 | `A00156` | `L0688` | `attention_context_representation` | 09/11 02:30 |

**Giới hạn của trích dẫn:** người viết review là học sinh / phụ huynh dùng app học toán và thẻ nhớ ở Mỹ, **không phải học viên L3 AI20K**. Người viết review thường đang bực, nên % không đại diện cho mọi người dùng. Data BTC không có chữ học viên viết (chỉ có độ dài), nên **chưa có trích dẫn nguyên văn nào của chính học viên L3** — phải lấy từ phỏng vấn.

## 4. Các nguồn có khớp nhau không

- **Data nói:** học viên L3 sai thì luôn thấy đáp án + lời giải (399/399), nhưng gần như không làm gì tiếp: 0/399 làm lại, ≤20,3% hỏi trợ giảng, chỉ 9 lần "sai rồi đúng" được ghi nhận.
- **Review nói:** người học muốn biết *vì sao* và *cách* làm, không chỉ đáp án (trích dẫn 1–3). Khi lời giải không đủ, họ tự mang câu hỏi sang AI khác (trích dẫn 4), và có người dùng công cụ chỉ để lấy đáp án (trích dẫn 5).
- **Khớp ở đâu:** cả hai cùng cho thấy *xem đáp án ≠ hiểu ra chỗ sai*. Review còn chỉ ra hai rủi ro thiết kế mà data không thấy được: lộ đáp án, và AI trả lời sai.
- **Lệch / chưa kiểm được:** review là người dùng khác (K-12, app toán). Data chỉ thấy hành vi, không thấy *vì sao* học viên L3 không hỏi tiếp: không cần, không có thời gian, hay không biết hỏi gì. Đây là điều phỏng vấn phải trả lời.

## 5. Kết luận

Giả thuyết ở `evidence/hypothesis.md`: **đúng (tạm)**.
- Data BTC đạt ngưỡng và ủng hộ: sai rất phổ biến (89,6% học viên), lời giải luôn hiện ra nhưng gần như không có bước gỡ sai nào theo sau (0/399 làm lại, ≤20,3% hỏi tiếp).
- Review công khai cho thấy cùng kiểu đau ở người học nói chung.

**Điều vẫn chưa biết:**
1. Vì sao học viên L3 không hỏi tiếp sau khi sai.
2. Mỗi lần tự tìm lại đoạn bài mất bao lâu — 5 phút ở `spec.md` §2 vẫn là *(tự ước tính)*.
3. Học viên có chịu viết một câu giải thích vì sao chọn đáp án không (data: chỉ 20 lần tự giải thích trên mọi câu).

→ Phải kiểm bằng ≥3 cuộc phỏng vấn học viên L3 (`evidence/interviews/kich-ban.md`), và ghi nguyên văn lời giải thích khi họ làm sai 5 câu gốc để thêm câu thử `nguoi_dung` (`eval/README.md` §2).

## Lịch hẹn (chỉ ghi vai và giờ, không tên)

| Vai | Giờ hẹn | Đã xong? |
|---|---|---|
| Học viên L3 (đi làm, học buổi tối) | *(nhóm điền)* | ☐ |
| Học viên L3 (học dồn cuối tuần) | *(nhóm điền)* | ☐ |
| Học viên L3 (mới vào ngành AI) | *(nhóm điền)* | ☐ |
