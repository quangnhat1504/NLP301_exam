# NLP301c PE — Cheat Sheet Phòng Thi (100% Python Standard Library)

> **Quy định FPTU Đà Nẵng:** Chỉ dùng thư viện chuẩn (`re`, `string`, `math`, `collections`, `itertools`). **CẤM `nltk`, `spacy`, `numpy`, `pandas`, `scikit-learn` trong `Q1.py..Q4.py`!**  
> **Mẹo phòng thi:** Các hàm bên dưới được đặt tên **trùng/sát nhất với tên hàm trong đề thi thật (FA25–SU26)** và ghi rõ `Input` $\rightarrow$ từng bước biến đổi $\rightarrow$ `Output` để đọc là hình dung được ngay.

---

## 1. Quy Luật Chung Của Các Đề Gần Đây (FA25 $\rightarrow$ SP26 $\rightarrow$ SU26)

| Câu | Điểm | Dạng bài thường gặp nhất | Tên hàm hay gặp trong đề |
| :---: | :---: | :--- | :--- |
| **Q1** | **2đ** | Làm sạch chuỗi cơ bản, đếm từ, xóa chữ số, Jaccard, trích Email | `normalize_sentence_case`, `clean_system_log`, `count_word_frequency`, `jaccard_similarity`, `extract_emails` |
| **Q2** | **2đ** | Khử lặp liên tiếp, Term Frequency, Bigram, lọc từ tích cực / từ dài | `remove_consecutive_words`, `remove_consecutive_chars`, `term_frequency`, `count_unique_bigrams`, `extract_usernames`, `extract_positive_words` |
| **Q3** | **3đ** | Regex trích xuất có điều kiện chặt hoặc đếm nhóm/tách câu | `word_length_counts`, `search_sentences`, `is_spam`, `extract_forum_tags`, `extract_capitalized_words`, `extract_job_titles`, `extract_alnum_with_digit` |
| **Q4** | **3đ** | Kiểm tra logic nhiều edge-case, lọc từ khóa stopwords, mảng 2D | `is_valid_ipv4`, `match_prefix`, `extract_keywords`, `are_identical_word_usage`, `has_repeated_questions`, `longest_word_per_sentence`, `is_isogram` |

---

## 2. Bộ Hàm Chuẩn Sát Đề Thi (Kèm Input / Biến Đổi / Output)

### Nhóm 1: Làm Sạch & Biến Đổi Chuỗi

```python
import re
import string

def normalize_sentence_case(text: str) -> str:
    # Input : "   nATURAL     LANGUAGE     PROCESSING is FUN."
    # Bước 1: Gộp mọi khoảng trắng thừa thành 1 dấu cách & cắt 2 đầu -> "nATURAL LANGUAGE PROCESSING is FUN."
    cleaned = re.sub(r"\s+", " ", text).strip()
    # Bước 2: Viết hoa đúng chữ cái đầu tiên, toàn bộ phần sau thành chữ thường
    # Output: "Natural language processing is fun."
    return cleaned.capitalize()


def clean_system_log(text: str) -> str:
    # Input : "Error404 occurred at 10:45 on server123"
    # Bước 1: Xóa toàn bộ chữ số -> "Error occurred at : on server"
    no_digits = re.sub(r"\d+", "", text)
    # Bước 2: Chuẩn hóa khoảng trắng nếu việc xóa số tạo ra nhiều dấu cách liền nhau
    # Output: "Error occurred at : on server"
    return re.sub(r"\s+", " ", no_digits).strip()


def remove_consecutive_chars(text: str) -> str:
    # Input : "heyyy!!! I loooove NLP"
    res = []
    # Bước 1: Duyệt từng ký tự, chỉ thêm vào stack nếu khác ký tự cuối cùng (phân biệt hoa/thường)
    for ch in text:
        if not res or ch != res[-1]:
            res.append(ch)
    # Output: "hey! I love NLP"
    return "".join(res)


def remove_consecutive_words(text: str) -> str:
    # Input : "This this is is a simple simple simple test"
    res = []
    # Bước 1: Tách từ theo khoảng trắng; so sánh .lower() với từ liền trước, giữ nguyên hoa/thường từ đầu
    for w in text.split():
        if not res or w.lower() != res[-1].lower():
            res.append(w)
    # Output: "This is a simple test"
    return " ".join(res)


def first2_last2_words(text: str) -> list[str]:
    # Input : "Hello, world! cat code."
    # Bước 1: Tách từ bỏ dấu câu -> ['Hello', 'world', 'cat', 'code']
    words = re.findall(r"\b\w+\b", text)
    # Bước 2: Lọc từ dài >= 4, ghép 2 ký tự đầu + 2 ký tự cuối
    # Output: ['Helo', 'wold', 'code']
    return [w[:2] + w[-2:] for w in words if len(w) >= 4]
```

---

### Nhóm 2: Đếm Tần Suất, TF, Bigram & Độ Tương Đồng

```python
import re
from collections import Counter

def count_word_frequency(text: str) -> dict[str, int]:
    # Input : "This phone is great! This phone is fast, and this phone is reliable."
    # Bước 1: Hạ chữ thường & tách từ alphanumeric -> ['this', 'phone', 'is', 'great', ...]
    words = re.findall(r"\b[a-z0-9]+\b", text.lower())
    # Bước 2: Đếm tần suất bằng Counter -> {'this': 3, 'phone': 3, 'is': 3, ...}
    counts = Counter(words)
    # Bước 3: Sắp xếp key tăng dần A-Z
    # Output: {'and': 1, 'fast': 1, 'great': 1, 'is': 3, 'phone': 3, 'reliable': 1, 'this': 3}
    return dict(sorted(counts.items()))


def term_frequency(text: str) -> list[str]:
    # Input : "Apple banana apple orange apple"
    # Bước 1: Tách từ lowercase -> ['apple', 'banana', 'apple', 'orange', 'apple'] (total = 5)
    words = re.findall(r"\b[a-z0-9]+\b", text.lower())
    total = len(words)
    if total == 0:
        return []
    counts = Counter(words)
    # Bước 2: Duyệt sorted(counts) A-Z, tính count / total làm tròn 2 chữ số
    # Output: ['apple: 0.60', 'banana: 0.20', 'orange: 0.20']
    return [f"{w}: {counts[w] / total:.2f}" for w in sorted(counts)]


def format_word_counts(text: str) -> str:
    # Input : "Banana, apple! Apple and banana?"
    # Bước 1: Tách từ lowercase -> ['banana', 'apple', 'apple', 'and', 'banana']
    words = re.findall(r"\b[a-z0-9]+\b", text.lower())
    counts = Counter(words)
    # Bước 2: Ghép "<số_lần><từ>" theo thứ tự A-Z
    # Output: "1and,2apple,2banana"
    return ",".join(f"{counts[w]}{w}" for w in sorted(counts))


def jaccard_similarity(s1: str, s2: str) -> float:
    # Input : s1 = "I love natural language processing", s2 = "I love language models"
    # Bước 1: Tạo tập từ duy nhất chữ thường cho mỗi câu
    set1 = set(re.findall(r"\b[a-z0-9]+\b", s1.lower()))  # {'i', 'love', 'natural', 'language', 'processing'}
    set2 = set(re.findall(r"\b[a-z0-9]+\b", s2.lower()))  # {'i', 'love', 'language', 'models'}
    union = set1 | set2                                   # 6 phần tử; giao (set1 & set2) có 3 phần tử
    # Output: 3 / 6 = 0.5
    return round(len(set1 & set2) / len(union), 2) if union else 0.0


def count_unique_bigrams(text: str) -> int:
    # Input : "smart phone with smart features and smart design"
    # Bước 1: Hạ chữ thường & tách theo khoảng trắng -> ['smart', 'phone', 'with', ...]
    words = text.lower().split()
    # Bước 2: Ghép từng cặp từ liền kề bằng zip(words, words[1:]) và đưa vào set để khử trùng
    # Output: 7
    return len(set(zip(words, words[1:])))


def word_length_counts(text: str) -> dict[int, int]:
    # Input : "AI makes language processing easier"
    # Bước 1: Tách từ bỏ dấu câu -> ['AI', 'makes', 'language', 'processing', 'easier']
    words = re.findall(r"\b\w+\b", text)
    # Bước 2: Đếm số từ theo len(w) và sắp xếp độ dài tăng dần
    # Output: {2: 1, 5: 1, 6: 1, 8: 1, 10: 1}
    return dict(sorted(Counter(len(w) for w in words).items()))


def sort_unique_by_frequency(text: str) -> list[str]:
    # Input : "Cat dog! cat bird, bird cat."
    words = re.findall(r"\b[a-z0-9]+\b", text.lower())
    counts = Counter(words)  # {'cat': 3, 'dog': 1, 'bird': 2}
    # Bước 1: Sort theo tuple (tần suất tăng dần, chữ cái A-Z)
    # Output: ['dog', 'bird', 'cat']
    return [w for w, _ in sorted(counts.items(), key=lambda item: (item[1], item[0]))]
```

---

### Nhóm 3: Trích Xuất Pattern Với Regex (`re`)

```python
import re
import string

def extract_emails(text: str) -> list[str]:
    # Input : "Please contact us at support@fpt.com or admin@khoahoc.org for assistance."
    # Bước 1: Khớp <tên>@<domain>.<đuôi>
    # Output: ['support@fpt.com', 'admin@khoahoc.org']
    return re.findall(r"[\w.-]+@[\w.-]+\.[a-zA-Z]+", text)


def extract_usernames(text: str) -> list[str]:
    # Input : "Thanks @alice for the update. Confirm with @bob and @alice."
    # Bước 1: Nhóm (...) chỉ lấy chữ+số sau '@' -> ['alice', 'bob', 'alice']
    matches = re.findall(r"@([A-Za-z0-9]+)", text)
    # Bước 2: Khử trùng & giữ nguyên thứ tự xuất hiện
    # Output: ['alice', 'bob']
    return list(dict.fromkeys(matches))


def extract_hashtags(text: str) -> list[str]:
    # Input : "Learning #Python and #NLP2026! Join #Python or #AI."
    # Bước 1: Bắt phần tên sau '#' -> ['Python', 'NLP2026', 'Python', 'AI']
    # Output: ['Python', 'NLP2026', 'AI']
    return list(dict.fromkeys(re.findall(r"#([A-Za-z0-9]+)", text)))


def extract_forum_tags(text: str) -> list[str]:
    # Input : "Discussing $AI and $MachineLearning in $2025 trends and $DataScience!"
    # Bước 1: Bắt '$' + chỉ chữ cái, dừng ở ranh giới từ \b (loại $2025)
    # Output: ['$AI', '$MachineLearning', '$DataScience']
    return re.findall(r"\$[A-Za-z]+\b", text)


def extract_alnum_with_digit(text: str) -> list[str]:
    # Input : "I bought 2apples and 3bananas but item#4 was missing"
    # Bước 1: Tách bằng .split() trước để giữ nguyên token dính ký tự lạ như 'item#4' rồi loại bỏ
    # Output: ['2apples', '3bananas']
    return [w for w in text.split() if w.isalnum() and any(c.isdigit() for c in w)]


def extract_job_titles(text: str) -> list[str]:
    # Input : "We are hiring Data Scientist and Software Engineer. Join as Junior Developer!"
    # Bước 1: [A-Z][a-z]+ bắt 1 từ Title Case; (?:\s+[A-Z][a-z]+)+ bắt thêm >= 1 từ Title Case nữa
    # Output: ['Data Scientist', 'Software Engineer', 'Junior Developer']
    return re.findall(r"\b[A-Z][a-z]+(?:\s+[A-Z][a-z]+)+\b", text)


def extract_capitalized_words(text: str) -> list[str]:
    # Input : "Apple announces new AI System in California."
    res = []
    for raw in text.split():
        # Bước 1: Bóc dấu câu hai đầu (tránh rớt 'California.')
        w = raw.strip(string.punctuation)
        # Bước 2: Chỉ gồm chữ cái, có chữ hoa đầu và phần còn lại viết thường (loại 'AI')
        if w and w.isalpha() and w != w.lower() and w[1:] == w[1:].lower():
            res.append(w)
    # Output: ['Apple', 'System', 'California']
    return res
```

---

### Nhóm 4: Lọc Từ, Stopwords, Truy Vấn Câu & Rút Gọn

```python
import re

def extract_keywords(sentence: str, stopwords: list[str]) -> list[str]:
    # Input : sentence = "AI is transforming the world!", stopwords = ['the', 'is', 'and']
    stop_set = {s.lower() for s in stopwords}
    # Bước 1: Hạ chữ thường & xóa dấu câu [.,!?] -> "ai is transforming the world"
    cleaned = re.sub(r"[.,!?]", "", sentence.lower())
    # Bước 2: Tách từ và giữ lại từ không nằm trong stop_set
    # Output: ['ai', 'transforming', 'world']
    return [w for w in cleaned.split() if w not in stop_set]


def search_sentences(paragraph: str, query: str) -> list[str]:
    # Input : paragraph = "Python is popular. NLP uses Python! Is Java useful?", query = "python"
    # Bước 1: Tách câu vẫn giữ nguyên dấu kết câu . ! ? -> ['Python is popular.', 'NLP uses Python!', 'Is Java useful?']
    sentences = [s.strip() for s in re.findall(r"[^.!?]+[.!?]?", paragraph) if s.strip()]
    # Bước 2: Khớp nguyên từ query (\b...\b) không phân biệt hoa thường
    pattern = re.compile(rf"\b{re.escape(query)}\b", re.IGNORECASE)
    # Output: ['Python is popular.', 'NLP uses Python!']
    return [s for s in sentences if pattern.search(s)]


def match_prefix(words: list[str], prefix: str) -> list[str]:
    # Input : words = ['apple', 'Application', 'apply', 'banana', 'apple'], prefix = "app"
    p = prefix.lower()
    # Bước 1: Lọc theo tiền tố không phân biệt hoa/thường & khử trùng giữ thứ tự -> ['apple', 'Application', 'apply']
    matched = list(dict.fromkeys(w for w in words if w.lower().startswith(p)))
    # Bước 2: Sắp xếp A-Z không phân biệt hoa/thường (tránh 'Application' đứng trước 'apple')
    # Output: ['apple', 'Application', 'apply']
    return sorted(matched, key=str.lower)


def longest_word_per_sentence(text: str) -> list[str]:
    # Input : "AI is transforming industries. NLP is very powerful!"
    # Bước 1: Tách thành từng câu -> ['AI is transforming industries', 'NLP is very powerful']
    sentences = [s.strip() for s in re.split(r"[.!?]+", text) if s.strip()]
    result = []
    for s in sentences:
        words = re.findall(r"\b[A-Za-z0-9]+\b", s)
        if words:
            # Bước 2: max(..., key=len) giữ từ đầu tiên nếu độ dài bằng nhau
            result.append(max(words, key=len))
    # Output: ['transforming', 'powerful']
    return result


def shorten_text(text: str, n: int) -> str:
    # Input : text = "The cat and the dog chased the bird", n = 1
    words = re.findall(r"\b\w+\b", text)
    if not words or n <= 0:
        return " ".join(words)
    # Bước 1: Tìm tập n từ xuất hiện nhiều nhất (lowercase) -> {'the'}
    counts = Counter(w.lower() for w in words)
    banned = {w for w, _ in counts.most_common(n)}
    # Bước 2: Loại bỏ các từ thuộc banned, giữ nguyên chữ gốc của các từ còn lại
    # Output: "cat and dog chased bird"
    return " ".join(w for w in words if w.lower() not in banned)
```

---

### Nhóm 5: Kiểm Tra Logic (`True` / `False`) & Mảng 2 Chiều

```python
import re
from collections import Counter

def is_spam(tweet: str) -> bool:
    # Input : "Buy now buy now buy now buy now amazing deal"
    words = re.findall(r"\b\w+\b", tweet.lower())
    # Bước 1: Kiểm tra xem có từ nào xuất hiện > 3 lần không ('buy': 4, 'now': 4)
    # Output: True
    return any(c > 3 for c in Counter(words).values())


def are_identical_word_usage(s1: str, s2: str) -> bool:
    # Input : s1 = "AI will change the world", s2 = "the world will change AI"
    w1 = re.findall(r"\b\w+\b", s1.lower())
    w2 = re.findall(r"\b\w+\b", s2.lower())
    # Bước 1: Hai câu dùng cùng bộ từ & cùng số lần nếu Counter(w1) == Counter(w2)
    # Output: True
    return Counter(w1) == Counter(w2)


def has_repeated_questions(text: str) -> bool:
    # Input : "Where is the library? What time does it open? Where is the library?"
    # Bước 1: Bắt tất cả câu kết thúc bằng '?', chuẩn hóa khoảng trắng & lowercase
    questions = [re.sub(r"\s+", " ", q.strip().lower()) for q in re.findall(r"[^.?!]+\?", text)]
    # Bước 2: Nếu độ dài list != độ dài set -> có câu hỏi lặp lại
    # Output: True
    return len(questions) != len(set(questions))


def is_isogram(sentence: str) -> bool:
    # Input : "lamp" -> True | "learning" -> False (chữ 'n' lặp 2 lần)
    # Bước 1: Chỉ giữ chữ cái (bỏ khoảng trắng, số, dấu câu) và hạ chữ thường
    letters = [ch.lower() for ch in sentence if ch.isalpha()]
    # Output: True nếu không có chữ cái nào lặp lại
    return len(letters) == len(set(letters))


def is_valid_ipv4(text: str) -> bool:
    # Input : "192.168.1.25" -> True | "192.168.1.-5" -> False
    parts = text.strip().split(".")
    # Bước 1: Phải có đúng 4 phần ngăn cách bởi '.'
    if len(parts) != 4:
        return False
    for p in parts:
        # Bước 2: Phải là chữ số ASCII (loại '-5', 'a', số Unicode lạ) và nằm trong 0..255
        if not (p.isascii() and p.isdigit()) or not (0 <= int(p) <= 255):
            return False
    return True


def build_word_vowels(words: list[str]) -> list[list[set[str]]]:
    # Input : ["cat", "dog", "code"]
    if not words:
        return []
    vowels = set("aeiou")
    items = [(len(w), sum(ch in vowels for ch in w.lower()), w) for w in words]
    max_l = max(l for l, _, _ in items)
    max_v = max(v for _, v, _ in items)
    # Bước 1: BẮT BUỘC dùng list comprehension để mỗi ô là 1 set độc lập (Cấm dùng *!)
    table = [[set() for _ in range(max_v + 1)] for _ in range(max_l + 1)]
    for l, v, w in items:
        table[l][v].add(w)
    # Output: table[3][1] == {'cat', 'dog'}, table[4][2] == {'code'}
    return table
```

---

### Nhóm 6: Thay Thế Các Dạng NLTK / spaCy Bằng 100% Pure Stdlib

```python
import re
from collections import Counter

def split_punctuation(text: str) -> list[str]:
    # Input : "Reset your password if you just can't remember your old one."
    # Bước 1: \w+ bắt phần chữ/số; [^\w\s]+ bắt cụm dấu câu đứng riêng (thay WordPunctTokenizer)
    # Output: ['Reset', 'your', 'password', 'if', 'you', 'just', 'can', "'", 't', 'remember', 'your', 'old', 'one', '.']
    return re.findall(r"\w+|[^\w\s]+", text)


def short_words_freqdist(text: str) -> list[str]:
    # Input : "a a a is is on hello world"
    # Bước 1: Tách từ chữ cái -> lọc từ len < 4 -> đếm bằng Counter.most_common()
    short_words = [w for w in re.findall(r"\b[a-zA-Z]+\b", text) if len(w) < 4]
    # Output: ['a', 'is', 'on']
    return [w for w, _ in Counter(short_words).most_common()]


def extract_pronouns(text: str) -> list[str]:
    # Input : "John is happy. He told his mom. She was elated"
    # Bước 1: Khớp các đại từ nhân xưng (bỏ đại từ sở hữu his, my, your...)
    # Output: ['He', 'She']
    return re.findall(r"\b(?:I|you|he|she|it|we|they|me|him|us|them)\b", text, flags=re.IGNORECASE)
```

---

## 3. Regex 4 Trục Cốt Lõi & Các Mẫu Hay Gặp

| Ký hiệu | Ý nghĩa | Ghi nhớ nhanh |
| :--- | :--- | :--- |
| `\b` | Word boundary | Khớp trọn từ `\bpython\b`, tránh dính chuỗi con |
| `\d` / `\D` | Chữ số / Không phải số | `\d{2}` đúng 2 chữ số; `\d+` nhiều chữ số |
| `\w` / `\s` | `[A-Za-z0-9_]` / khoảng trắng | `re.sub(r"\s+", " ", text).strip()` |
| `(...)` vs `(?:...)` | Capture vs Non-capture | `re.findall` chỉ trả phần trong `(...)`! Dùng `(?:...)` khi gom nhóm lặp hoặc OR |
| `^` và `$` | Đầu chuỗi & Cuối chuỗi | Kiểm tra toàn bộ chuỗi khớp mẫu |

- **Chuỗi chứa ít nhất 3 chữ số (PDF Q1.1):** `r"^(?:.*\d){3,}"` *(hoặc `sum(c.isdigit() for c in s) >= 3`)*
- **Bắt đầu 1 chữ thường, kết thúc bằng 2 chữ số hoặc 3 nguyên âm (PDF Q1.2):** `r"^[a-z].*(?:\d{2}|[aeiouAEIOU]{3})$"`
- **Biểu thức số học (`5*6+9`, `12-3`):** `r"\b\d+(?:[+\-*/]\d+)+\b"`

---

## 4. Bẫy Kinh Điển Cần Tránh Trong Phòng Thi

1. **Dấu câu dính vào từ:** đối chiếu kỹ Output mẫu của đề (nếu đề mẫu ra `'n,'` từ `'nam,'` như câu PDF Q3 thì dùng `.split()`; nếu đề nói *"ignore punctuation"* thì dùng `re.findall(r"\b\w+\b", text)`).
2. **Đặt tên folder/file:** **KHÔNG** thêm tên/MSSV trừ khi đề thi viết rõ bắt buộc thêm.
3. **Thư viện:** Chỉ dùng Python Standard Library trong `Q1.py..Q4.py`!
4. **Mảng 2 chiều:** `[[set() for _ in range(cols)] for _ in range(rows)]` (không dùng `*`).
5. **`.split()` vs `.split(" ")`:** Luôn dùng `.split()` (không đối số) để tránh sinh chuỗi rỗng `""`.
