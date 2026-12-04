# Quy Chế Thi PE NLP301c & Hướng Dẫn Phòng Thi (PEA + VS Code)

**Thí sinh:** Đặng Quang Nhật  
**MSSV:** `DE200497`  
**Thư mục nộp bài bắt buộc:** `NhatDQ_DE200497_NLP301c`

---

## 1. Quy Định Bắt Buộc Trong `NLP301c PE INSTRUCTIONS` (Mất 0 Điểm Nếu Sai)

Theo tờ hướng dẫn chính thức của đề thi `NLP301c PE INSTRUCTIONS`:

1. **Tên thư mục nộp bài:**
   - Quy tắc: `<Ten><ChuCaiDauHoDem>_<MSSV>_NLP301c`
   - Ví dụ đề bài: Nguyễn Thế Hùng, `SE09234` $\rightarrow$ `HungNT_SE09234_NLP301c`
   - Của bạn: **Đặng Quang Nhật**, `DE200497` $\rightarrow$ **`NhatDQ_DE200497_NLP301c`**
2. **Tên file bài làm bên trong thư mục:**
   - Phải đặt chính xác: `Q1.py`, `Q2.py`, `Q3.py`, `Q4.py` (viết hoa chữ `Q`, đúng đuôi `.py`).
   - Không bỏ thừa file nháp, không bỏ file `.zip`, không bỏ thư mục `nltk_data` hay `.venv` vào trong `NhatDQ_DE200497_NLP301c/`.
3. **Quy tắc 0 điểm:**
   > *"If the folder is submitted incorrectly, it will get ZERO"*
   - Nộp sai tên thư mục $\rightarrow$ **0 điểm**.
   - Nén `.zip` bị lồng 2 lớp folder (ví dụ mở zip ra thấy `NhatDQ_DE200497_NLP301c/NhatDQ_DE200497_NLP301c/Q1.py`) hoặc không có folder gốc (chỉ thấy `Q1.py..Q4.py` ở ngoài cùng tùy yêu cầu phần mềm) $\rightarrow$ rất nguy hiểm, **luôn kiểm tra cấu trúc trước khi nộp**.
   - Nếu phần mềm thi PE (PEA) yêu cầu **chọn cả thư mục** thay vì file zip: chọn đúng thư mục `NhatDQ_DE200497_NLP301c`. Nếu yêu cầu **nộp file `.zip`**: dùng script `python pe_exam_kit/check_and_zip.py --zip` để nén sạch tự động.

---

## 2. Lưu Ý Khi Thi Trên Phần Mềm PE (PEA) & VS Code

### A. Trước khi vào phòng thi (làm ở nhà)
1. Chạy kiểm tra môi trường 1 lệnh:
   ```powershell
   python pe_exam_kit/verify_env.py
   python pe_exam_kit/test_pe_kit.py
   ```
2. Đảm bảo đã có đủ offline:
   - Python 3.8+ (hiện tại: `3.13.13` tại `C:\Program Files\Python313\python.exe`)
   - NLTK + bộ **`book`** + `punkt_tab`, `averaged_perceptron_tagger_eng`, `maxent_ne_chunker_tab`, `wordnet`, `omw-1.4` trong `C:\Users\qnhat\AppData\Roaming\nltk_data`
   - spaCy + model **`en_core_web_sm`**
3. Reset bộ template sạch sẵn cho buổi thi:
   ```powershell
   python pe_exam_kit/check_and_zip.py --reset
   ```

### B. Khi mở phần mềm thi PE (PEA) & VS Code trong phòng thi
1. **Môi trường phòng thi thường mất mạng (Offline) & bị giám sát màn hình / process:**
   - **TUYỆT ĐỐI KHÔNG** viết `nltk.download(...)` hay `spacy.cli.download(...)` trong `Q1.py..Q4.py` (sẽ bị treo/lỗi khi máy thi không có internet hoặc trên máy chấm).
   - **TUYỆT ĐỐI KHÔNG** import file tự tạo bên ngoài (như `import nlp_pe_lib` hay `from core_templates import ...`). Mỗi file `Q1.py..Q4.py` khi nộp lên server chấm sẽ chạy **độc lập hoàn toàn** — chỉ dùng thư viện chuẩn (`re`, `string`, `collections`, `math`, `os`) hoặc `nltk`, `spacy`.
   - Nếu quy chế phòng thi cấm AI assistant / extension bên thứ 3 trong VS Code: hãy mở một **VS Code Profile sạch ("Exam Mode")** chỉ giữ Python extension chính chủ trước khi vào giờ thi.
2. **Kiểm tra Python Interpreter trong VS Code:**
   - Nhấn `Ctrl+Shift+P` $\rightarrow$ `Python: Select Interpreter` $\rightarrow$ chọn đúng `C:\Program Files\Python313\python.exe` (nơi đã cài sẵn `nltk` và `spacy`).
3. **Chỉ import thư viện thực sự cần ở từng câu:**
   - Trên Windows với Python 3.13 + nhiều gói cài sẵn, lần đầu `import nltk` hoặc `import spacy` có thể mất vài chục giây đến ~1–3 phút (do load/quét module). Vì vậy ở các câu chỉ dùng xử lý chuỗi/Regex (`Q1`, `Q2`, `Q3`), chỉ `import re`, `from collections import Counter` để chạy tức thì `< 1s`; chỉ `import nltk` / `import spacy` ở câu nào đề yêu cầu dùng chúng.
4. **Bật Auto Save hoặc nhớ `Ctrl+S`:**
   - Rất nhiều thí sinh sửa code xong chưa `Ctrl+S` mà đã nộp folder/zip $\rightarrow$ file nộp vẫn là template cũ!
   - Trước khi nộp, chạy:
     ```powershell
     python pe_exam_kit/check_and_zip.py
     ```
     (hoặc `python pe_exam_kit/check_and_zip.py --zip` nếu cần file `.zip`).
4. **Đọc kỹ 2 dạng đề thi NLP301c trong PEA:**
   - **Dạng hàm (`Implement the solution as a function...`, phổ biến ở FA25/SP26/SU26):**
     - Nếu đề chỉ định tên hàm cụ thể (ví dụ `def percent(word, text):`), **giữ nguyên đúng tên hàm và thứ tự tham số**.
     - Nếu đề không ép tên hàm, đặt tên rõ ràng + giữ phần `if __name__ == "__main__":` chạy thử với Sample Input trong đề.
     - Trả về đúng kiểu dữ liệu (`return` `str`, `int`, `float`, `list`, `dict`, `bool`), không để hàm `return None` do quên `return` (chỉ `print` trong hàm mà không `return` là lỗi phổ biến!).
   - **Dạng đọc file (`upper.txt` $\rightarrow$ `lower.txt` như SU24 Q2):**
     - Dùng đường dẫn tương đối (`"upper.txt"`, `"lower.txt"`), tuyệt đối không hardcode `C:\Users\qnhat\...`.
     - Nếu đề cho sẵn file dữ liệu đính kèm trong gói đề PEA, nhớ giữ nguyên file dữ liệu nếu đề yêu cầu hoặc chỉ xử lý theo đúng hướng dẫn câu đó.

---

## 3. Quy Trình 5 Bước Làm Bài Trong 90 Phút

1. **Phút 0–5:** Mở đề trên PEA $\rightarrow$ đọc lướt cả 4 câu $\rightarrow$ phân loại câu dễ (Q1/Q2 thường là String/Regex/Counter) làm trước lấy điểm chắc chắn.
2. **Phút 5–45:** Code Q1, Q2, Q3 ngay vào `NhatDQ_DE200497_NLP301c/Q1.py..Q3.py` (có thể tra nhanh `pe_exam_kit/PE_CHEATSHEET.md` hoặc copy snippet từ `pe_exam_kit/nlp_pe_lib.py` nếu thi được phép mở tài liệu cục bộ / dùng để luyện trước).
3. **Phút 45–75:** Code Q4 (thường là Logic edge-case như IPv4/Isogram/Repeated question, mảng 2 chiều `word_vowels[l][v]`, hoặc NLTK/spaCy).
4. **Phút 75–85:** Test lại từng câu bằng Sample Input **và** tự chế 3 edge cases (chuỗi rỗng `""`, chuỗi toàn dấu cách `"   "`, dấu câu dính từ `"dogs!"`, chữ hoa/thường lẫn lộn).
5. **Phút 85–90:** Chạy `python pe_exam_kit/check_and_zip.py --zip` $\rightarrow$ kiểm tra lại tên thư mục `NhatDQ_DE200497_NLP301c` $\rightarrow$ nộp lên PEA và kiểm tra xác nhận nộp thành công!
