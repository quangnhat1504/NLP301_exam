# NLP301 Exam - Cẩm Nang Ôn Thi & Bộ Khung Code Chuẩn

Kho lưu trữ tài liệu, khung code chuẩn và các hàm mẫu xử lý ngôn ngữ tự nhiên (NLP) phục vụ kỳ thi Practical Exam (PE) môn **NLP301**.

> 📅 **Lộ trình ôn tập 4 ngày:** Xem chi tiết tại [ROADMAP.md](file:///C:/Users/ADMIN/_Project/NLP301_exam/ROADMAP.md) (từ String/Data Structures -> Regex 4 trục -> Logic & Edge Cases -> NLTK/spaCy).

---

## CHẶNG 1: BỘ KHUNG CODE CHUẨN (CORE TEMPLATES)

Mọi bài thi gần đây (đặc biệt kỳ SU26) đều yêu cầu viết dưới dạng hàm (`def ...`) và chạy thử với ví dụ mẫu. Dưới đây là 6 bộ khung code rút gọn, tối ưu cho tốc độ viết trong phòng thi.

---

### Nhóm 1: Làm sạch & Chuẩn hóa văn bản

```python
import re, string

# 1A. Chuẩn hóa khoảng trắng + Sentence case (SU26)
def normalize_sentence_case(text: str) -> str:
    cleaned = re.sub(r'\s+', ' ', text).strip()
    return cleaned.capitalize()  # Chữ đầu viết hoa, còn lại viết thường

# 1B. Xóa toàn bộ chữ số & chuẩn hóa khoảng trắng (SP26)
def remove_digits(text: str) -> str:
    no_digits = re.sub(r'\d+', '', text)
    return re.sub(r'\s+', ' ', no_digits).strip()

# 1C. Xóa ký tự lặp liên tiếp (case-sensitive) (SP26)
def remove_consecutive_chars(text: str) -> str:
    res = []
    for ch in text:
        if not res or ch != res[-1]:
            res.append(ch)
    return ''.join(res)

# 1D. Xóa từ lặp liên tiếp (case-insensitive, giữ nguyên chữ hoa/thường của từ đầu) (SU26)
def remove_consecutive_words(text: str) -> str:
    res = []
    for w in text.split():
        if not res or w.lower() != res[-1].lower():
            res.append(w)
    return ' '.join(res)
```

---

### Nhóm 2: Thống kê tần suất, N-gram & Độ tương đồng

```python
import re
from collections import Counter

# Hàm tách từ chuẩn (bỏ dấu câu, chuyển chữ thường)
def tokenize_clean(text: str) -> list[str]:
    return re.findall(r'\b[a-z0-9]+\b', text.lower())
    # Lưu ý: nếu đề chỉ yêu cầu bỏ dấu câu cụ thể như . , ! ?
    # thì dùng: re.sub(r'[.,!?]', '', text.lower()).split()

# 2A. Đếm tần suất từ, trả về dict sắp xếp A-Z (FA25, SP26)
def word_frequency(text: str) -> dict[str, int]:
    counts = Counter(tokenize_clean(text))
    return dict(sorted(counts.items()))

# 2B. Term Frequency (count / total), sắp xếp A-Z, làm tròn 2 chữ số (SU26)
def term_frequency(text: str) -> list[str]:
    words = tokenize_clean(text)
    total = len(words)
    if total == 0:
        return []
    counts = Counter(words)
    return [f"{w}: {counts[w] / total:.2f}" for w in sorted(counts)]

# 2C. Jaccard Similarity giữa 2 câu (SU26)
def jaccard_similarity(s1: str, s2: str) -> float:
    set1, set2 = set(tokenize_clean(s1)), set(tokenize_clean(s2))
    union = set1 | set2
    return round(len(set1 & set2) / len(union), 2) if union else 0.0

# 2D. Đếm số lượng Unique Bigrams (SP26)
def count_unique_bigrams(text: str) -> int:
    words = text.lower().split()
    bigrams = set(zip(words, words[1:]))
    return len(bigrams)

# 2E. Đếm số từ theo từng độ dài, sắp xếp độ dài tăng dần (SU26)
def word_length_counts(text: str) -> dict[int, int]:
    words = re.findall(r'\b\w+\b', text)
    counts = Counter(len(w) for w in words)
    return dict(sorted(counts.items()))
```

---

### Nhóm 3: Trích xuất Pattern với Regex (`re`)

```python
import re

# 3A. Trích xuất email (chứa @ và ít nhất 1 dấu . sau @) (SP26)
def extract_emails(text: str) -> list[str]:
    return re.findall(r'[\w.-]+@[\w.-]+\.[a-zA-Z]+', text)

# 3B. Trích xuất @username (bỏ @, không trùng, GIỮ THỨ TỰ) (SP26)
def extract_usernames(text: str) -> list[str]:
    matches = re.findall(r'@([A-Za-z0-9]+)', text)
    return list(dict.fromkeys(matches))

# 3C. Trích xuất $tag chỉ gồm chữ cái sau $ (SP26)
def extract_tags(text: str) -> list[str]:
    return re.findall(r'\$[A-Za-z]+\b', text)

# 3D. Từ chỉ gồm chữ + số (alphanumeric) và có ít nhất 1 chữ số (FA25)
def extract_alnum_with_digit(text: str) -> list[str]:
    # Tách theo khoảng trắng trước để loại luôn các token dính ký tự lạ như "item#4"
    return [w for w in text.split() if w.isalnum() and any(c.isdigit() for c in w)]

# 3E. Trích xuất Job Title viết hoa đầu mỗi từ, >= 2 từ (SP26)
def extract_job_titles(text: str) -> list[str]:
    return re.findall(r'\b[A-Z][a-z]+(?:\s+[A-Z][a-z]+)+\b', text)
```

#### Bảng tra cứu Regex cốt lõi cho phòng thi

| Ký hiệu | Ý nghĩa | Ứng dụng thực tế trong đề PE |
| :--- | :--- | :--- |
| `\b` | Ranh giới từ (word boundary) | Khớp trọn vẹn từ `\bpython\b`, tránh dính chuỗi con |
| `\d` / `\D` | Chữ số `[0-9]` / Không phải chữ số | Xóa timestamp `\d+` |
| `\s` / `\S` | Khoảng trắng / Không phải khoảng trắng | Gộp nhiều dấu cách `\s+` |
| `\w` | Chữ cái, chữ số, gạch dưới `[A-Za-z0-9_]` | Tách token cơ bản |
| `(...)` vs `(?:...)` | Nhóm bắt giữ vs nhóm không bắt giữ | `re.findall` chỉ trả về nội dung trong `(...)`, dùng `(?:...)` khi gom nhóm lặp mà vẫn lấy cả chuỗi |
| `[A-Z][a-z]+` | Từ dạng Title Case (chữ đầu hoa, sau thường) | Lọc tên riêng, tiêu đề, job title |

---

### Nhóm 4: Lọc từ, Khử trùng giữ thứ tự & Tách câu truy vấn

```python
import re

# 4A. Khử trùng lặp GIỮ THỨ TỰ (dùng chung cho mọi bài)
def unique_preserve_order(items: list) -> list:
    return list(dict.fromkeys(items))

# 4B. Loại bỏ Stopwords cố định (SP26)
def extract_keywords(sentence: str, stopwords: list[str]) -> list[str]:
    stop_set = set(stopwords)  # Chuyển sang set để tra cứu O(1)
    cleaned = re.sub(r'[.,!?]', '', sentence.lower())
    return [w for w in cleaned.split() if w not in stop_set]

# 4C. Tách đoạn thành câu (giữ dấu . ? !) & lọc câu chứa từ khóa trọn vẹn (SU26)
def search_sentences(paragraph: str, query: str) -> list[str]:
    sentences = [s.strip() for s in re.findall(r'[^.!?]+[.!?]?', paragraph) if s.strip()]
    pattern = re.compile(rf'\b{re.escape(query)}\b', re.IGNORECASE)
    return [s for s in sentences if pattern.search(s)]

# 4D. Lọc từ theo Prefix (không phân biệt hoa thường, khử trùng, sort A-Z theo lower) (SU26)
def match_prefix(words: list[str], prefix: str) -> list[str]:
    p = prefix.lower()
    matched = list(dict.fromkeys(w for w in words if w.lower().startswith(p)))
    return sorted(matched, key=str.lower)
```

---

### Nhóm 5: Kiểm tra Logic (True / False)

```python
import re
from collections import Counter

# 5A. Phát hiện Spam (có từ xuất hiện > 3 lần) (SP26)
def is_spam(tweet: str) -> bool:
    words = re.findall(r'\b\w+\b', tweet.lower())
    return any(c > 3 for c in Counter(words).values())

# 5B. Kiểm tra 2 câu giống nhau về tần suất từ (SP26)
def is_same_word_usage(s1: str, s2: str) -> bool:
    w1 = re.findall(r'\b\w+\b', s1.lower())
    w2 = re.findall(r'\b\w+\b', s2.lower())
    return Counter(w1) == Counter(w2)

# 5C. Phát hiện câu hỏi lặp lại kết thúc bằng '?' (SP26)
def has_repeated_question(text: str) -> bool:
    questions = [q.strip().lower() for q in re.findall(r'[^.!?]+\?', text)]
    return len(questions) != len(set(questions))

# 5D. Kiểm tra Isogram (không lặp chữ cái, bỏ qua hoa thường & ký tự không phải chữ) (FA25)
def is_isogram(sentence: str) -> bool:
    letters = [ch.lower() for ch in sentence if ch.isalpha()]
    return len(letters) == len(set(letters))

# 5E. Kiểm tra địa chỉ IPv4 hợp lệ (SU26)
def is_valid_ipv4(text: str) -> bool:
    parts = text.strip().split('.')
    if len(parts) != 4:
        return False
    for p in parts:
        if not (p.isascii() and p.isdigit()):
            return False
        val = int(p)
        if not (0 <= val <= 255):
            return False
        # Nếu đề cấm số 0 đứng đầu (vd "01"): if len(p) > 1 and p[0] == '0': return False
    return True
```

---

### Nhóm 6: Phòng thủ NLTK & spaCy (cho đề kiểu SU23 / SP24)

```python
# 6A. Tách toàn bộ dấu câu thành token riêng bằng NLTK (SU23)
from nltk.tokenize import WordPunctTokenizer
tokens = WordPunctTokenizer().tokenize(text)

# 6B. Đếm tần suất & sắp xếp giảm dần bằng NLTK FreqDist (SU23)
from nltk import FreqDist
fdist = FreqDist(words)
top_words = [w for w, _ in fdist.most_common()]  # hoặc fdist.most_common(k)

# 6C. Trích xuất toàn bộ danh từ bằng spaCy (SP24)
import spacy
nlp = spacy.load("en_core_web_sm")
doc = nlp(text)
nouns = [token.text for token in doc if token.pos_ in ("NOUN", "PROPN")]
```

---

### Ghi chú nhỏ trước khi qua Chặng 2

> Ở Nhóm 3E (`extract_job_titles`), regex `r'\b[A-Z][a-z]+(?:\s+[A-Z][a-z]+)+\b'` khớp với các ví dụ như `'Data Scientist'`, `'Software Engineer'`, `'Junior Developer'`. 
> 
> *Lưu ý (Inference):* Nếu đầu câu có 2 từ viết hoa liền nhau (ví dụ *"The Manager"*), regex thuần sẽ bắt luôn trừ khi có ngữ cảnh POS/NER — đây là giới hạn chung của dạng bài rule-based trong đề PE.
