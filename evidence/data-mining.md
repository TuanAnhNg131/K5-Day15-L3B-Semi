# Đào data — cách đếm và kết quả

> Điền ở guide bước 1.2. Repo chỉ chứa số đã tổng hợp và vài mã dòng ví dụ, không chép lại nguyên file data.

## 1. Cách đếm (viết trước khi chạy)

- **Data dùng:** `data/preclass/` của BTC: nhật ký hành vi đã ẩn danh trên trang pre-class, 05/11 → 25/11/2026 (21 ngày có dòng trong `answers.csv`). File dùng: `answers.csv`, `chat.csv`, `rewards.csv`, `events.csv`.
- **Đếm gì:**
  1. Số lần trả lời **sai ngay lần đầu** ở phần ôn tập cuối ngày.
  2. Trong các lần sai đó, bao nhiêu lần được xem đáp án ngay.
  3. Bao nhiêu lần sau đó học viên hỏi trợ giảng trong 60 phút.
  4. Bao nhiêu lần được làm lại cùng câu.
  5. Ý kiến thức nào có tỉ lệ đúng lần đầu thấp nhất.
- **Lọc:**
  - `answers.csv`: `nguon = pre_post_post` (bài kiểm tra sau khi học, tức phần ôn tập cuối ngày), `lan_thu = 1`, `was_correct ∈ {True, False}`.
  - Câu hỏi trợ giảng: một dòng `chat.csv` cùng `hv`, có `asked_at` trong khoảng 0–60 phút sau `created_at` của lần sai.
  - Làm lại: cùng `hv` + `ref` có `lan_thu ≥ 2`.
  - Ý kiến thức: gộp `pre_post_post` và `video_quiz`, chỉ xếp hạng ý có **≥20** lần trả lời đầu.
- **Mẫu số:**
  - Với tỉ lệ theo *lần*: số lần sai lần đầu (399).
  - Với tỉ lệ theo *người*: số học viên **có làm ôn tập** (77), **không phải** 436 người có hoạt động hay 721 tài khoản.
- **Script:** [`evidence/count.py`](count.py), chỉ dùng thư viện chuẩn.
  - Chạy: `python evidence/count.py <đường dẫn data/preclass>`.
  - Mặc định đọc `data-btc/preclass`; thư mục này đã nằm trong `.gitignore` nên không commit data.

## 2. Đọc trước, đếm sau

Nhóm đã đọc `README.md`, `column_dictionary.csv`, `event_types.csv` và các dòng đầu của từng file. Các *kiểu* hành vi thấy được:
- **Trả lời câu hỏi:** ôn tập cuối ngày (`pre_post_post`, 1.970 dòng) chiếm đa số. Câu hỏi giữa video gần như không có dòng trả lời (`video_quiz`, 7 dòng). Ngoài ra có bước mini lab (`thuc_hanh`, 519 dòng) và ô tự giải thích (`giai_thich`, 20 dòng).
- **Sau khi trả lời:** học viên luôn thấy đáp án ngay (`co_feedback`). Data không có dòng nào cho thấy học viên được làm lại cùng câu.
- **Hỏi AI:** chủ yếu hỏi trợ giảng dưới video (1.108/1.260 lượt). Ngoài ra có trả lời bạn học AI và bôi đen slide để hỏi (433 lần).
- **Tua video:** tua lùi nhiều hơn tua tới, 2.602 so với 1.641 lần (`video_seeked`).
- **Sổ hiểu bài:** ít dùng, 228 lần mở của 51 học viên.

## 3. Kết quả

| Đếm gì | x / N | % | Ghi chú |
|---|---|---|---|
| Học viên làm ôn tập có ≥1 lần sai lần đầu | 69 / 77 | 89,6% | Mẫu số là người có làm ôn tập |
| Đúng lần đầu ở ôn tập | 1.569 / 1.968 | 79,7% | Vậy có 399 lần sai |
| Lần sai được xem đáp án ngay (`co_feedback = True`) | 399 / 399 | 100% | Trang luôn hiện đáp án |
| Lần sai **có** câu hỏi trợ giảng trong 60 phút sau | 81 / 399 | 20,3% | Đếm mọi câu hỏi, kể cả câu không liên quan, nên đây là **cận trên** |
| Lần sai được làm lại cùng câu (`lan_thu ≥ 2`) | 0 / 399 | 0% | Có thể trang không cho làm lại |
| Thưởng `sua_sai` (sai, xem lời giải, rồi đúng một câu khác cùng ý) | 9 lần | — | Trên 399 lần sai |

**Ý kiến thức đúng lần đầu thấp nhất** (≥20 lần trả lời đầu):

| Ý kiến thức (`kc_code`) | Bài | Đúng lần đầu |
|---|---|---|
| `agentic_fit_scoring_decision` | Day03 · chatbot-to-agentic-agent | 8/20 (40,0%) |
| `cot_task_fit` | Day04 · prompt-engineering-tool-calling | 16/27 (59,3%) |
| `chatbot_is_app_around_model` | Day01 · ai-llm-foundation | 25/41 (61,0%) |
| `select_rule_workflow_agent_level` | Day02 · ai-problem-definition | 15/23 (65,2%) |
| `complete_ai_problem_statement` | Day02 · ai-problem-definition | 15/23 (65,2%) |

→ Đây là 5 ý kiến thức nhóm chọn làm phạm vi cho lát cắt.

**Số cho hướng so sánh** (dùng ở bảng impact `spec.md` §2):

| Đếm gì | x / N | % |
|---|---|---|
| Câu hỏi trợ giảng ≤15 ký tự bị giám khảo AI chấm "không bám bài" (`rubric_bam_bai = 0`) | 84 / 150 | 56,0% |
| Câu hỏi trợ giảng >15 ký tự bị chấm "không bám bài" | 177 / 1.110 | 15,9% |
| Lần mở mini lab không làm xong (kể cả bấm bỏ qua) | 194 / 538 | 36,1% |

## 4. Ví dụ cụ thể: lần sai không có câu hỏi trợ giảng nào sau đó

Mã đã ẩn danh. Nhóm không đoán ai là ai.

1. `A00611` · `L0213` · `chatbot_is_app_around_model` · 05/11 13:11 UTC
2. `A00288` · `L0510` · `model_tier_selection` · 06/11 00:32 UTC
3. `A00887` · `L0585` · `prompt_scope_types` · 08/11 18:04 UTC
4. `A00031` · `L0510` · `double_diamond_problem_discovery` · 09/11 00:57 UTC
5. `A00156` · `L0688` · `attention_context_representation` · 09/11 02:30 UTC

## 5. Giới hạn của data

- Data cho biết học viên **làm gì**, không cho biết **vì sao**. Data không có nội dung chữ, nên không biết học viên hiểu nhầm *kiểu gì*.
- **Chỉ 77/436 học viên có hoạt động từng làm ôn tập.** Số ở đây là của nhóm 77 người này, **không phải % của toàn khoá**.
- Mỗi ý kiến thức trong bảng chỉ có **1 câu hỏi**, nên tỉ lệ sai phản ánh câu đó chứ chưa chắc phản ánh cả ý.
- Học viên có thể đã học lại ngoài trang: hỏi bạn, Discord, ChatGPT riêng, LMS. Data không thấy được những việc đó, nên 20,3% có thể thấp hơn thực tế.
- "Có câu hỏi trợ giảng trong 60 phút" không chắc là hỏi về câu vừa sai, nên đó là cận trên.
- Giờ trong data là UTC; giờ Việt Nam = UTC + 7.

→ **Kiểm lại bằng phỏng vấn** ≥3 học viên L3 ngoài nhóm (`evidence/interviews/`):
- Sau khi sai, họ làm gì?
- Có giải thích lại được đáp án không?
- Có dùng kênh ngoài trang không?
