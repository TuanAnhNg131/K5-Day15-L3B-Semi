# Data card — dữ liệu bản chạy thử dùng

> Bản đầu CP2 (27/11/2026). Không commit nguyên file data BTC cấp; repo chỉ có số đã tổng hợp và mã dòng làm ví dụ.

## Dataset 1 · Ngân hàng Gỡ sai (`data/gosai_bank.json`) — `synthetic`, nhóm tự dựng

| | |
|---|---|
| Dùng để làm gì | Nguồn cho **mọi công cụ** trong `codebase/tools.py` (`get_question`, `list_misconceptions`, `list_passages`, `get_passage`, `get_twin_question`, `check_answer`) và cho nhãn mong đợi của `eval/benchmark.csv` |
| Từ đâu | **Nhóm tự viết** bằng lời của mình theo hiểu biết về bài Day01–04. **Không** chép nguyên văn trang pre-class hay tài liệu khoá. Chọn 5 ý kiến thức (`kc_code`) có tỉ lệ đúng lần đầu thấp nhất trong data BTC (`evidence/data-mining.md`); mỗi câu gốc ghi `data_ref` = mã câu thật trong `answers.csv` (`ref`), vì data chỉ có mã câu, không có đề |
| Xử lý những bước gì | Viết tay → soát bằng script: mỗi ý đúng 1 đoạn chính · mọi mã đoạn của kiểu hiểu nhầm đều có thật · lựa chọn đúng của câu tương tự **không trùng ≥4 từ liền nhau** với đoạn bài nào (để không "đọc đoạn là thấy đáp án"). Đã sửa 3 câu (D01-T3, D03-T1, D03-T2) sau lần soát này |
| Số dòng / số đoạn | 5 ý kiến thức · **15 đoạn bài** (3/ý, 5 đoạn chính) · **17 kiểu hiểu nhầm** (3–4/ý) · **20 câu trắc nghiệm** (5 câu gốc + 15 câu tương tự) |
| Phiên bản / ngày lấy | v1 · 27/11/2026 · người viết: Nguyễn Anh Quân (theo phân công ở canvas) |
| Nhãn | `synthetic` — không có seed vì viết tay, không sinh bằng máy |
| Giới hạn | **Chưa được TA / lab coach duyệt** — nội dung kiến thức có thể lệch với cách bài giảng thật trình bày (đặc biệt bộ 5 tiêu chí ở `agentic_fit_scoring_decision` là nhóm tự dựng lại). Kiểu hiểu nhầm do nhóm **đoán** từ đề, chưa lấy từ lời học viên thật (data không có chữ học viên viết) → cần phỏng vấn để kiểm. Mỗi ý chỉ 3 câu tương tự nên học viên sai nhiều lần sẽ hết câu. **Data tự dựng không phải bằng chứng pain** |

| Ý kiến thức (`kc_code`) | Bài | Mã câu thật (`data_ref`) | Đúng lần đầu ở câu đó (data) |
|---|---|---|---|
| `chatbot_is_app_around_model` | Day01 · ai-llm-foundation | `d01-on-chatbot-la-ung-dung` | 25/41 |
| `complete_ai_problem_statement` | Day02 · ai-problem-definition | `d02-on-truong-ranh-gioi` | 15/23 |
| `select_rule_workflow_agent_level` | Day02 · ai-problem-definition | `d02-on-can-agent` | 15/23 |
| `agentic_fit_scoring_decision` | Day03 · chatbot-to-agentic-agent | `d03-on-tong-5-diem` | 8/20 |
| `cot_task_fit` | Day04 · prompt-engineering-tool-calling | `d04-on-cot-hai` | 16/27 |

*(Đếm trên `answers.csv`, `nguon = pre_post_post`, `lan_thu = 1`, theo `ref`.)*

## Dataset 2 · Data pre-class BTC cấp (`data/preclass/` trong repo đề) — thật, đã ẩn danh

| | |
|---|---|
| Dùng để làm gì | Đào bằng chứng pain (`evidence/data-mining.md`) · chọn 5 ý kiến thức · neo mã câu thật cho câu gốc. **Không** đưa vào model, không công cụ nào đọc file này |
| Từ đâu | Data BTC cấp, `data/preclass/` (`answers.csv`, `chat.csv`, `rewards.csv`, `events.csv`), 05/11 → 25/11/2026 |
| Xử lý những bước gì | BTC đã ẩn danh (mã `L0001…`, không tên / email). Nhóm chỉ lọc và đếm bằng `evidence/count.py`; để file gốc ngoài repo (`data-btc/`, đã có trong `.gitignore`) |
| Số dòng | `answers.csv` 3.776 · `chat.csv` 1.260 · `rewards.csv` 228 · `events.csv` 107.709 · 436 học viên có hoạt động |
| Phiên bản / ngày lấy | Bản trong repo đề, lấy 27/11/2026 |
| Nhãn | thật (đã ẩn danh) |
| Giới hạn | Không có chữ học viên viết, chỉ có độ dài. Cả bộ chỉ có 20 lần học viên tự giải thích (`nguon = giai_thich`), không lần nào ở 5 câu trên → không lấy được lời giải thích thật làm câu thử. Chỉ thấy hành vi trên trang pre-class |

## Dataset 3 · Bộ câu thử (`eval/benchmark.csv`)

24 câu (thuong 11 · kho 9 · tu_choi 4). Input là JSON `{qid, chosen, explanation}` hoặc `{twin_qid, chosen}`. **Lời giải thích trong input đều do nhóm viết (`tu_viet`)** — chưa có câu nào từ lời người dùng thật; sẽ bổ sung từ phỏng vấn trước CP3 (xem `eval/README.md` mục 2).
