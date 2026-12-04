# Bộ Kit Chuẩn Bị Thi PE NLP301c (`pe_exam_kit`)

**Thí sinh:** Đặng Quang Nhật (`DE200497`)  
**Thư mục nộp bài:** [`../NhatDQ_DE200497_NLP301c/`](../NhatDQ_DE200497_NLP301c/)

## Cấu trúc bộ kit

| Tệp | Mục đích |
| :--- | :--- |
| [`PE_RULES_AND_VSCODE_GUIDE.md`](./PE_RULES_AND_VSCODE_GUIDE.md) | Quy chế thi PE, lưu ý phần mềm PEA + VS Code, checklist 90 phút & lỗi 0 điểm |
| [`PE_CHEATSHEET.md`](./PE_CHEATSHEET.md) | Cheat sheet tra cứu nhanh (Regex 4 trục, String/Collections, NLTK/spaCy, bẫy đề) |
| [`nlp_pe_lib.py`](./nlp_pe_lib.py) | Thư viện helper đóng gói các hàm NLP chuẩn PE + bộ nạp `nltk_data` offline |
| [`sample_pdf_solutions.py`](./sample_pdf_solutions.py) | Lời giải & test cho 4 câu hỏi mẫu trong PDF `NLP301c PE INSTRUCTIONS` |
| [`verify_env.py`](./verify_env.py) | Kiểm tra Python, NLTK `book` + taggers/tokenizers, spaCy `en_core_web_sm` |
| [`check_and_zip.py`](./check_and_zip.py) | Kiểm tra cấu trúc nộp bài, chạy thử `Q1.py..Q4.py`, đóng gói `.zip`, `--reset` template |
| [`test_pe_kit.py`](./test_pe_kit.py) | Chạy toàn bộ unit test cho `nlp_pe_lib`, câu mẫu PDF và validator/zipper |

## Lệnh dùng nhanh

```powershell
# 1. Kiểm tra môi trường & tài nguyên offline trước khi thi
python pe_exam_kit/verify_env.py

# 2. Chạy toàn bộ unit test của bộ kit
python pe_exam_kit/test_pe_kit.py

# 3. Reset Q1.py..Q4.py trong NhatDQ_DE200497_NLP301c/ về template sạch
python pe_exam_kit/check_and_zip.py --reset

# 4. Kiểm tra bài làm & đóng gói file nộp NhatDQ_DE200497_NLP301c.zip
python pe_exam_kit/check_and_zip.py --zip
```
