# Nội Quy Phòng Thi PE NLP301c (Phòng Khảo Thí · FPTU Đà Nẵng)

> **Cập nhật theo văn bản chính thức `PHÒNG KHẢO THÍ - FPTU ĐÀ NẴNG` (NLP301c · Coursera):**
> Hãy đọc kỹ 4 quy định sống còn bên dưới — có nhiều điểm **khác hoàn toàn** so với file PDF cũ!

---

## 1. Bốn Quy Định Bắt Buộc (Sai Là 0 Điểm Hoặc Vi Phạm Quy Chế)

### A. Đặt tên file & folder bài làm (ẨN DANH)
- **KHÔNG dùng tên hoặc mã sinh viên** khi đặt tên file / folder bài làm, **trừ khi đề thi yêu cầu**.
- Đề thi yêu cầu đặt tên thế nào thì **đặt đúng y hệt như vậy**.
- Bên trong folder bài làm chỉ chứa các file riêng cho từng câu: **`Q1.py`**, **`Q2.py`**, **`Q3.py`**, **`Q4.py`**.
- **Nộp (submit) cả folder** lên server. **Nộp folder sai quy định sẽ bị 0 điểm.**
- *(Lưu ý: Đã chuẩn bị sẵn 2 thư mục template chuẩn 100% stdlib: `PE_SUBMISSION_TEMPLATE/` khi đề không yêu cầu tên/MSSV — đổi tên theo đề; và `NhatDQ_DE200497_NLP301c/` khi đề có yêu cầu format `YourName_YourRollNumber_NLP301c`.)*

### B. Cấm tuyệt đối thư viện bên thứ ba (`Library restriction`)
- **ĐƯỢC DÙNG:** **Chỉ thư viện chuẩn của Python (Python Standard Library)** — ví dụ: `re`, `string`, `math`, `collections`, `itertools`, `functools`, `os`, `json`.
- **KHÔNG ĐƯỢC DÙNG:** **NLTK, NumPy, pandas, scikit-learn, spaCy hoặc bất kỳ gói nào cài bằng `pip`** trong các file `Q1.py` – `Q4.py`!
- *(Ghi chú: Máy đã cài sẵn Python `3.13.13` và bộ NLTK `book` theo mục Student preparation, nhưng trong file code nộp bài `Q1.py..Q4.py`, tuyệt đối KHÔNG `import nltk`, `import spacy`, `import numpy`, `import pandas`, `import sklearn`.)*

### C. Hậu kiểm & Nhật ký hệ thống (`Write Logs`)
- Mọi thao tác trên máy tính trong quá trình làm bài được phần mềm thi ghi nhật ký (`write logs`), lưu trên máy chủ nhà trường và làm bằng chứng xử lý khi vi phạm.
- **Trước khi vào thi:**
  - Tắt hết các ứng dụng đang chạy không liên quan (Edge, Zalo, Notion, Discord, VPN/Tailscale/OpenVPN, Parsec, Docker, OneDrive...).
  - Chỉ dùng phần mềm thi do nhà trường cung cấp và tài liệu được phép.
  - Nếu dùng VS Code: nên mở một **VS Code Profile sạch** hoặc **tắt/disable các AI coding extensions** (GitHub Copilot, Tabnine, Claude Code...) để tránh bị ghi nhận vi phạm.
- Nếu có sự cố kỹ thuật: báo ngay cho giám thị để ghi nhận, sau đó email Phòng Khảo Thí để xem xét.

---

## 2. Công Cụ Kiểm Tra Tự Động Trước Khi Nộp (`check_and_zip.py`)

Trước khi nộp folder bài làm, chạy 1 lệnh kiểm tra để đảm bảo không dính bất kỳ lỗi nào:

```powershell
# Kiểm tra folder đúng quy định theo tên đề yêu cầu (thay TEN_FOLDER bằng tên trong đề)
python pe_exam_kit/check_and_zip.py --folder TEN_FOLDER

# Nếu cần nén .zip đúng chuẩn
python pe_exam_kit/check_and_zip.py --folder TEN_FOLDER --zip
```

Script tự động kiểm tra bằng AST:
1. Folder có chứa `Q1.py`, `Q2.py`, `Q3.py`, `Q4.py` đầy đủ không, có file rác không.
2. Có lỡ `import` bất kỳ module nào ngoài `sys.stdlib_module_names` (như `nltk`, `spacy`, `numpy`, `pandas`...) không $\rightarrow$ báo **`[FAIL]`** ngay!
3. Có lỡ ghi tên hoặc MSSV trong tên folder / code khi đề không yêu cầu không.
4. Cú pháp (`SyntaxError`) và chạy thử cả 4 file có bị lỗi runtime không.
