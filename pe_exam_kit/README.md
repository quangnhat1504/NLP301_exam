# Bộ Kit Chuẩn Bị Thi PE NLP301c (`pe_exam_kit`)

> **Tuân thủ Nội quy Phòng Khảo Thí FPTU Đà Nẵng:**
> - **KHÔNG** dùng tên hoặc MSSV khi đặt tên file/folder (trừ khi đề yêu cầu).
> - **CHỈ** dùng Python Standard Library (`re`, `string`, `math`, `collections`, `itertools`) trong `Q1.py`–`Q4.py` (**CẤM** `nltk`, `spacy`, `numpy`, `pandas`, `scikit-learn` hay gói `pip`).

## Hai thư mục template sạch (100% Python stdlib)
- [`../PE_SUBMISSION_TEMPLATE/`](../PE_SUBMISSION_TEMPLATE/) — dùng khi đề **không** yêu cầu ghi tên/MSSV (đổi tên theo đúng đề yêu cầu).
- [`../NhatDQ_DE200497_NLP301c/`](../NhatDQ_DE200497_NLP301c/) — dùng sẵn ngay khi đề **có** yêu cầu format `YourName_YourRollNumber_NLP301c`.

## Cấu trúc bộ kit (gọn cho phòng thi)

| Tệp / Thư mục | Mục đích |
| :--- | :--- |
| [`PE_RULES_AND_VSCODE_GUIDE.md`](./PE_RULES_AND_VSCODE_GUIDE.md) | Nội quy Phòng Khảo Thí FPTU Đà Nẵng, lưu ý `write logs`, cấm pip packages & ẩn danh |
| [`PE_CHEATSHEET.md`](./PE_CHEATSHEET.md) | Cheat sheet 100% Python stdlib (kèm `# Search`, `# Input`, `# Bước`, `# Output` & công thức dự phòng) |
| [`python_cheatsheets/`](./python_cheatsheets/README.md) | Bộ cheat sheet riêng cho `str`, `list`, `tuple`, `set`, `dict`, `Counter`, built-ins & `re` |
| [`check_and_zip.py`](./check_and_zip.py) | Kiểm tra AST chặn thư viện ngoài stdlib, chặn lộ tên/MSSV, chạy thử & đóng gói `.zip` |

## Lệnh dùng nhanh

```powershell
# 1. Reset lại Q1.py..Q4.py về template sạch chuẩn stdlib
python pe_exam_kit/check_and_zip.py --reset --folder TEN_FOLDER_DE_YEU_CAU

# 2. Kiểm tra folder bài làm đúng tên đề yêu cầu (vd: PaperNo_1)
python pe_exam_kit/check_and_zip.py --folder TEN_FOLDER_DE_YEU_CAU

# 3. Kiểm tra & đóng gói file .zip sạch
python pe_exam_kit/check_and_zip.py --folder TEN_FOLDER_DE_YEU_CAU --zip
```
