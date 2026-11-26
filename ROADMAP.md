# Lộ trình 4 ngày Master Foundation NLP301c

## Ngày 1: String & Cấu trúc dữ liệu
- [x] Phân biệt hành vi hàm chuỗi: `.split()` vs `.split(' ')`, `.strip()`, `.capitalize()`, ASCII sort với `key=str.lower`
  - *Lưu ý:* Nắm rõ lỗi sinh chuỗi rỗng và lỗi thứ tự chữ hoa đứng trước chữ thường
- [x] Nắm nguyên tắc thời điểm làm sạch: "tách trước, lọc sau" vs "làm sạch trước, tách sau"
  - *Lưu ý:* So sánh case `item#4` (phải loại) và case `great!` (bỏ dấu câu giữ từ)
- [x] Ôn 6 cấu trúc dữ liệu cốt lõi: `set`, `dict.fromkeys`, `Counter`, list-stack (`res[-1]`), `zip` sliding window, multi-key `sorted`
  - *Lưu ý:* Ghi nhớ từ khóa đề bài tương ứng với từng cấu trúc
- [x] Thực hành code không nhìn mẫu 5 hàm: chuẩn hóa khoảng trắng/sentence case, xóa lặp liên tiếp (ký tự & từ), Word Freq/TF, Jaccard, Bigrams đa tiêu chí
  - *Lưu ý:* Đóng gói chuẩn dạng `def func(...) -> ...` và tự chạy thử

---

## Ngày 2: Lắp ghép Regex từ 4 trục
- [x] Học 4 trục Regex: Character Class (`\d`, `\w`, `\s`, `[^...]`), Quantifier (`?`, `*`, `+`, `{m,n}`), Boundary (`^`, `$`, `\b`), Group (`(...)` vs `(?:...)`)
  - *Lưu ý:* Hiểu rõ vì sao `re.findall()` trả về khác nhau giữa `(...)` và `(?:...)`
- [x] Phân biệt 4 hàm module `re`: `re.findall`, `re.search`, `re.sub`, `re.split` cùng `re.escape` và `re.IGNORECASE`
  - *Lưu ý:* Chú ý cách truyền biến query động vào `\b{re.escape(q)}\b`
- [x] Thực hành tự lắp ghép 6 pattern: Email, `@username` (bỏ `@`, giữ thứ tự), `$tag` chỉ chữ cái, Title Case, Job Title từ 2 từ trở lên, tách câu giữ dấu `.!?`
  - *Lưu ý:* Giải thích lại được từng ký hiệu trong pattern mình tự viết

---

## Ngày 3: Logic & Tư duy Edge Cases
- [x] Nắm 4 khuôn mẫu kiểm tra Logic (`True`/`False`): ngưỡng lặp, so sánh `Counter`, độ duy nhất bằng `set`, validate miền giá trị số
  - *Lưu ý:* Áp dụng cho Spam, Same word usage, Isogram, Repeated question, IPv4
- [x] Thực hành code 5 bài Logic & Truy vấn: Spam detector, Repeated question, Isogram, IPv4 validator, Search sentence & Prefix match
  - *Lưu ý:* Kết hợp chuẩn hóa + Regex + cấu trúc dữ liệu của Ngày 1 và Ngày 2
- [x] Rèn kỹ năng tự viết test biên: tạo tối thiểu 3 edge cases cho mỗi hàm ở trên
  - *Lưu ý:* Chuỗi rỗng, toàn dấu cách, 1 từ duy nhất, dấu câu dính từ, viết hoa toàn bộ

---

## Ngày 4: NLTK/spaCy & Rà soát
- [x] Thiết lập & kiểm tra môi trường phòng thi cục bộ: `nltk` (collection `book`, `punkt`, `stopwords`) và `spacy` (`en_core_web_sm`)
  - *Lưu ý:* Chạy thử import và load model để chắc chắn không lỗi thiếu dữ liệu
- [x] Nắm API cốt lõi: `WordPunctTokenizer`, `FreqDist` (`most_common`), `spacy` Doc & lọc `token.pos_` (`NOUN`, `PROPN`)
  - *Lưu ý:* Hiểu sự khác biệt giữa tách từ bằng Regex thuần và `WordPunctTokenizer`
- [x] Thực hành 4 bài thư viện & cấu trúc nâng cao: tách dấu câu NLTK, lọc từ ngắn với `FreqDist`, trích danh từ `spaCy`, mảng 2 chiều `word_vowels[l][v]`
  - *Lưu ý:* Hoàn thành bài tập phòng thủ cho dạng đề SU23/SP24
- [x] Tổng kết không mở tài liệu: tự vẽ lại Pipeline 4 bước và viết nhanh 1 bài đại diện cho mỗi nhóm dạng bài
  - *Lưu ý:* Đánh dấu những lỗi sai lặp lại để ưu tiên sửa trước khi sang giai đoạn giải đề PE
