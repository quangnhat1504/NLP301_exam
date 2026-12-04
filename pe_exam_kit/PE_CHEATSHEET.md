# NLP301c PE — Cheat Sheet Phòng Thi (100% Python Standard Library)

> **Quy định FPTU Đà Nẵng:** Chỉ dùng thư viện chuẩn (`re`, `string`, `math`, `collections`, `itertools`). **CẤM `nltk`, `spacy`, `numpy`, `pandas`, `scikit-learn` trong `Q1.py..Q4.py`!**  
> **Cách dùng file này:** Mỗi dạng câu hỏi gồm **Hàm chuẩn sát đề thi** + **Các biến thể (Variants) hay đổi đề** kèm `# Input` $\rightarrow$ `# Bước biến đổi` $\rightarrow$ `# Output` để đối chiếu trong 5 giây.

---

## 1. Quy Luật Chung Của Các Đề Gần Đây (FA25 $\rightarrow$ SP26 $\rightarrow$ SU26)

| Câu | Điểm | Dạng bài thường gặp nhất | Tên hàm hay gặp trong đề |
| :---: | :---: | :--- | :--- |
| **Q1** | **2đ** | Làm sạch chuỗi cơ bản, đếm từ, xóa chữ số, Jaccard, trích Email | `normalize_sentence_case`, `clean_system_log`, `count_word_frequency`, `jaccard_similarity`, `extract_emails` |
| **Q2** | **2đ** | Khử lặp liên tiếp, Term Frequency, Bigram, lọc từ tích cực / từ dài | `remove_consecutive_words`, `remove_consecutive_chars`, `term_frequency`, `count_unique_bigrams`, `extract_usernames`, `extract_positive_words` |
| **Q3** | **3đ** | Regex có điều kiện chặt hoặc đếm nhóm/tách câu | `word_length_counts`, `search_sentences`, `is_spam`, `extract_forum_tags`, `extract_capitalized_words`, `extract_job_titles`, `extract_alnum_with_digit` |
| **Q4** | **3đ** | Logic nhiều edge-case, lọc từ khóa stopwords, mảng 2D | `is_valid_ipv4`, `match_prefix`, `extract_keywords`, `are_identical_word_usage`, `has_repeated_questions`, `longest_word_per_sentence`, `is_isogram` |

---

## 2. Bộ Hàm Chuẩn & Biến Thể Theo Từng Nhóm Câu Hỏi

### Nhóm 1: Làm Sạch & Biến Đổi Chuỗi

#### 1.1 Chuẩn hóa khoảng trắng + Sentence case / Title case / Nhiều câu
```python
import re

# [GỐC - SU26] Chuẩn hóa khoảng trắng + Sentence case cả chuỗi
def normalize_sentence_case(text: str) -> str:
    # Input : "   nATURAL     LANGUAGE     PROCESSING is FUN."
    # Bước 1: Gộp khoảng trắng thành 1 dấu cách & strip 2 đầu -> "nATURAL LANGUAGE PROCESSING is FUN."
    cleaned = re.sub(r"\s+", " ", text).strip()
    # Bước 2: Viết hoa đúng chữ cái đầu tiên, còn lại chữ thường
    # Output: "Natural language processing is fun."
    return cleaned.capitalize()

# [VARIANT A] Đổi từng câu riêng biệt thành Sentence case (khi có nhiều câu . ! ?)
def normalize_multi_sentences(text: str) -> str:
    # Input : "  hello   WORLD.  how ARE you?  fine! "
    # Bước 1: Tách từng câu giữ dấu .!? -> ['hello WORLD.', 'how ARE you?', 'fine!']
    parts = [re.sub(r"\s+", " ", s).strip().capitalize() for s in re.findall(r"[^.!?]+[.!?]?", text) if s.strip()]
    # Output: "Hello world. How are you? Fine!"
    return " ".join(parts)

# [VARIANT B] Title Case từng từ (chữ đầu mỗi từ viết hoa)
def normalize_title_case(text: str) -> str:
    # Input : "   nATURAL   language   PROCESSING  "
    # Output: "Natural Language Processing"
    return " ".join(w.capitalize() for w in text.split())
```

#### 1.2 Xóa / Thay thế chữ số & ký tự đặc biệt
```python
import re

# [GỐC - SP26] Xóa toàn bộ chữ số (kể cả dính vào chữ như Error404)
def clean_system_log(text: str) -> str:
    # Input : "Error404 occurred at 10:45 on server123"
    # Bước 1: Xóa mọi chữ số \d+ -> "Error occurred at : on server"
    no_digits = re.sub(r"\d+", "", text)
    # Bước 2: Gộp khoảng trắng thừa -> "Error occurred at : on server"
    return re.sub(r"\s+", " ", no_digits).strip()

# [VARIANT A] Chỉ xóa số ĐỨNG RIÊNG LẺ (giữ nguyên 'Error404', 'server123')
def remove_standalone_numbers(text: str) -> str:
    # Input : "Error404 occurred at 10 and 45 on server123"
    # Bước 1: \b\d+\b chỉ khớp số tách biệt -> "Error404 occurred at  and  on server123"
    # Output: "Error404 occurred at and on server123"
    return re.sub(r"\s+", " ", re.sub(r"\b\d+\b", "", text)).strip()

# [VARIANT B] Che (mask) chữ số bằng '*' hoặc '#' (ẩn SĐT / thẻ / log)
def mask_digits(text: str, mask_char: str = "*") -> str:
    # Input : "Order 1234 paid at 09:30"
    # Output: "Order **** paid at **:**"
    return re.sub(r"\d", mask_char, text)

# [VARIANT C] Xóa cả số lẫn ký tự đặc biệt, chỉ giữ chữ cái & khoảng trắng
def keep_letters_only(text: str) -> str:
    # Input : "User_12: Hello@2026! NLP#1"
    # Output: "User Hello NLP"
    return re.sub(r"\s+", " ", re.sub(r"[^a-zA-Z\s]", " ", text)).strip()
```

#### 1.3 Khử lặp ký tự / Khử lặp từ
```python
# [GỐC - SP26] Xóa ký tự lặp liên tiếp (phân biệt hoa/thường)
def remove_consecutive_chars(text: str) -> str:
    # Input : "heyyy!!! I loooove NLP"
    res = []
    for ch in text:
        if not res or ch != res[-1]:
            res.append(ch)
    # Output: "hey! I love NLP"
    return "".join(res)

# [VARIANT A] Kéo dài quá k ký tự -> rút gọn tối đa k ký tự giống nhau liên tiếp (vd k=2: "sooooo" -> "soo")
def limit_consecutive_chars(text: str, max_repeat: int = 2) -> str:
    # Input : "sooooo goooood!!", max_repeat = 2
    res = []
    for ch in text:
        if len(res) < max_repeat or any(res[-i] != ch for i in range(1, max_repeat + 1)):
            res.append(ch)
    # Output: "soo good!!"
    return "".join(res)

# [GỐC - SU26] Xóa từ lặp LIỀN KỀ (ignore case, giữ nguyên chữ gốc của từ đầu)
def remove_consecutive_words(text: str) -> str:
    # Input : "This this is is a simple simple simple test"
    res = []
    for w in text.split():
        if not res or w.lower() != res[-1].lower():
            res.append(w)
    # Output: "This is a simple test"
    return " ".join(res)

# [VARIANT B] Xóa từ trùng TOÀN VĂN BẢN (kể cả không đứng cạnh nhau, ignore case)
def remove_all_duplicate_words(text: str) -> str:
    # Input : "This is a test and this IS fun"
    seen = set()
    res = []
    for w in text.split():
        key = w.lower()
        if key not in seen:
            seen.add(key)
            res.append(w)
    # Output: "This is a test and fun"
    return " ".join(res)
```

#### 1.4 Biến đổi ký tự trong từ (PDF Q3 & `nlp301c_mẫu`)
```python
import re

# [GỐC - PDF Q3] Ghép ký tự đầu + cuối của từ >= 3 ký tự (dùng .split() nên giữ dấu câu dính từ nếu đề mẫu giữ)
def concat_first_last(text: str) -> list[str]:
    # Input : "xin chao viet nam, chao cac ban"
    # Output: ['xn', 'co', 'vt', 'n,', 'co', 'cc', 'bn']
    return [w[0] + w[-1] for w in text.split() if len(w) >= 3]

# [VARIANT A] Ghép 2 ký tự đầu + 2 ký tự cuối của từ >= 4 ký tự (bỏ dấu câu)
def first2_last2_words(text: str) -> list[str]:
    # Input : "Hello, world! cat code."
    # Output: ['Helo', 'wold', 'code']
    return [w[:2] + w[-2:] for w in re.findall(r"\b\w+\b", text) if len(w) >= 4]

# [VARIANT B] Nhân đôi nguyên âm và chèn 'l' ở giữa
def double_vowels_with_l(text: str) -> str:
    # Input : "cat" -> "calat" | "Apple" -> "Alapplele"
    return re.sub(r"([aeiouAEIOU])", lambda m: m.group(1) + "l" + m.group(1), text)
```

---

### Nhóm 2: Đếm Tần Suất, TF, Bigram & Độ Tương Đồng

#### 2.1 Đếm tần suất & sắp xếp theo nhiều kiểu đầu ra
```python
import re
from collections import Counter

# [GỐC - FA25/SP26] Trả dict tần suất sắp xếp theo từ A-Z
def count_word_frequency(text: str) -> dict[str, int]:
    # Input : "This phone is great! This phone is fast."
    words = re.findall(r"\b[a-z0-9]+\b", text.lower())
    # Output: {'fast': 1, 'great': 1, 'is': 2, 'phone': 2, 'this': 2}
    return dict(sorted(Counter(words).items()))

# [VARIANT A] Sắp xếp từ duy nhất theo TẦN SUẤT TĂNG DẦN (hòa -> A-Z)
def sort_unique_by_frequency(text: str) -> list[str]:
    # Input : "Cat dog! cat bird, bird cat."
    counts = Counter(re.findall(r"\b[a-z0-9]+\b", text.lower()))  # {'cat': 3, 'dog': 1, 'bird': 2}
    # Output: ['dog', 'bird', 'cat']
    return [w for w, _ in sorted(counts.items(), key=lambda item: (item[1], item[0]))]

# [VARIANT B] Top K từ phổ biến nhất theo TẦN SUẤT GIẢM DẦN (hòa -> A-Z)
def top_k_words(text: str, k: int = 3) -> list[tuple[str, int]]:
    # Input : "b a b c a b", k = 2
    counts = Counter(re.findall(r"\b[a-z0-9]+\b", text.lower()))
    # Output: [('b', 3), ('a', 2)]
    return sorted(counts.items(), key=lambda item: (-item[1], item[0]))[:k]

# [VARIANT C] Term Frequency ('word: 0.xx') sắp xếp A-Z
def term_frequency(text: str) -> list[str]:
    # Input : "Apple banana apple orange apple" (total = 5)
    words = re.findall(r"\b[a-z0-9]+\b", text.lower())
    total = len(words)
    if total == 0:
        return []
    counts = Counter(words)
    # Output: ['apple: 0.60', 'banana: 0.20', 'orange: 0.20']
    return [f"{w}: {counts[w] / total:.2f}" for w in sorted(counts)]

# [VARIANT D] Format chuỗi "<count><word>" ngăn cách bởi dấu phẩy, sort A-Z
def format_word_counts(text: str) -> str:
    # Input : "Banana, apple! Apple and banana?"
    counts = Counter(re.findall(r"\b[a-z0-9]+\b", text.lower()))
    # Output: "1and,2apple,2banana"
    return ",".join(f"{counts[w]}{w}" for w in sorted(counts))
```

#### 2.2 Jaccard Similarity & N-gram (Bigram / Trigram)
```python
import re
from collections import Counter

# [GỐC - SU26] Jaccard giữa 2 câu ở mức TỪ (word-level)
def jaccard_similarity(s1: str, s2: str) -> float:
    # Input : s1 = "I love NLP", s2 = "I love AI"
    set1 = set(re.findall(r"\b[a-z0-9]+\b", s1.lower()))
    set2 = set(re.findall(r"\b[a-z0-9]+\b", s2.lower()))
    union = set1 | set2
    # Output: 2 / 4 = 0.5
    return round(len(set1 & set2) / len(union), 2) if union else 0.0

# [VARIANT A] Jaccard ở mức BIGRAM hoặc KÝ TỰ (nếu đề đổi đơn vị so sánh)
def jaccard_bigram_similarity(s1: str, s2: str) -> float:
    # Input : s1 = "a b c", s2 = "a b d" -> bigrams {('a','b'),('b','c')} vs {('a','b'),('b','d')}
    w1 = re.findall(r"\b[a-z0-9]+\b", s1.lower())
    w2 = re.findall(r"\b[a-z0-9]+\b", s2.lower())
    b1, b2 = set(zip(w1, w1[1:])), set(zip(w2, w2[1:]))
    union = b1 | b2
    # Output: 1 / 3 = 0.33
    return round(len(b1 & b2) / len(union), 2) if union else 0.0

# [GỐC - SP26] Đếm số lượng Unique Bigrams
def count_unique_bigrams(text: str) -> int:
    # Input : "smart phone with smart features and smart design"
    words = text.lower().split()
    # Output: 7
    return len(set(zip(words, words[1:])))

# [VARIANT B] Tổng quát hóa đếm Unique N-grams (n=2: bigram, n=3: trigram) & Top N-grams
def count_unique_ngrams(text: str, n: int = 2) -> int:
    # Input : "a b c a b c", n = 3 -> trigrams: ('a','b','c'), ('b','c','a'), ('c','a','b'), ('a','b','c')
    words = re.findall(r"\b[a-z0-9]+\b", text.lower())
    if len(words) < n:
        return 0
    # Output: 3
    return len({tuple(words[i : i + n]) for i in range(len(words) - n + 1)})
```

#### 2.3 Thống kê độ dài từ & Độ dài trung bình
```python
import re
from collections import Counter

# [GỐC - SU26] Đếm số từ theo từng độ dài (tăng dần)
def word_length_counts(text: str) -> dict[int, int]:
    # Input : "AI makes language processing easier"
    words = re.findall(r"\b\w+\b", text)
    # Output: {2: 1, 5: 1, 6: 1, 8: 1, 10: 1}
    return dict(sorted(Counter(len(w) for w in words).items()))

# [VARIANT A] Gom nhóm danh sách các từ theo độ dài (giữ thứ tự hoặc sort)
def group_words_by_length(text: str) -> dict[int, list[str]]:
    # Input : "I see dogs and cats"
    groups: dict[int, list[str]] = {}
    for w in re.findall(r"\b\w+\b", text):
        groups.setdefault(len(w), []).append(w)
    # Output: {1: ['I'], 3: ['see', 'and'], 4: ['dogs', 'cats']}
    return dict(sorted(groups.items()))

# [VARIANT B] Tính độ dài từ trung bình (làm tròn 2 chữ số)
def average_word_length(text: str) -> float:
    # Input : "I see dogs" -> (1 + 3 + 4) / 3 = 2.67
    words = re.findall(r"\b\w+\b", text)
    return round(sum(len(w) for w in words) / len(words), 2) if words else 0.0
```

---

### Nhóm 3: Trích Xuất Pattern Với Regex (`re`)

```python
import re
import string

# [GỐC - SP26] Trích xuất tất cả Email hợp lệ
def extract_emails(text: str) -> list[str]:
    # Input : "Contact support@fpt.com or admin@khoahoc.org."
    # Output: ['support@fpt.com', 'admin@khoahoc.org']
    return re.findall(r"[\w.-]+@[\w.-]+\.[a-zA-Z]+", text)

# [VARIANT A] Chỉ lọc email thuộc domain cụ thể (vd @fpt.edu.vn) hoặc lấy phần username trước @
def extract_fpt_emails(text: str) -> list[str]:
    # Input : "Mail a@gmail.com or sv@fpt.edu.vn" -> ['sv@fpt.edu.vn']
    return re.findall(r"\b[\w.-]+@fpt\.edu\.vn\b", text, flags=re.IGNORECASE)

def extract_email_domains(text: str) -> list[str]:
    # Input : "Mail a@fpt.com and b@ai.org" -> ['fpt.com', 'ai.org']
    return re.findall(r"[\w.-]+@([\w.-]+\.[a-zA-Z]+)", text)

# [GỐC - SP26] Trích @username (bỏ @, không trùng, giữ thứ tự)
def extract_usernames(text: str) -> list[str]:
    # Input : "Hi @alice, @bob and @alice!" -> ['alice', 'bob']
    return list(dict.fromkeys(re.findall(r"@([A-Za-z0-9]+)", text)))

# [VARIANT B] Trích #hashtag (bỏ #) hoặc giữ # (tùy đề: bỏ dấu () nếu muốn giữ #)
def extract_hashtags(text: str) -> list[str]:
    # Input : "Learning #Python and #NLP2026! Join #Python." -> ['Python', 'NLP2026']
    return list(dict.fromkeys(re.findall(r"#([A-Za-z0-9]+)", text)))

# [GỐC - SP26] Trích $tag chỉ gồm chữ cái (loại $2025)
def extract_forum_tags(text: str) -> list[str]:
    # Input : "Discussing $AI and $2025 and $DataScience!" -> ['$AI', '$DataScience']
    return re.findall(r"\$[A-Za-z]+\b", text)

# [GỐC - FA25] Từ chỉ gồm chữ + số và có ít nhất 1 chữ số (loại token có ký tự lạ như item#4)
def extract_alnum_with_digit(text: str) -> list[str]:
    # Input : "I bought 2apples and 3bananas but item#4 was missing" -> ['2apples', '3bananas']
    return [w for w in text.split() if w.isalnum() and any(c.isdigit() for c in w)]

# [VARIANT C] Trích biểu thức số học (bỏ số đứng lẻ)
def extract_arithmetic_expressions(text: str) -> list[str]:
    # Input : "Compute 5*6+9 and 12-3, ignore 42." -> ['5*6+9', '12-3']
    return re.findall(r"\b\d+(?:[+\-*/]\d+)+\b", text)

# [GỐC - SP26] Job Title viết hoa đầu mỗi từ, >= 2 từ
def extract_job_titles(text: str) -> list[str]:
    # Input : "We are hiring Data Scientist and Junior Developer!" -> ['Data Scientist', 'Junior Developer']
    return re.findall(r"\b[A-Z][a-z]+(?:\s+[A-Z][a-z]+)+\b", text)

# [GỐC - SP26] Từ Title Case 1 từ (Apple, System; loại AI viết hoa toàn bộ)
def extract_capitalized_words(text: str) -> list[str]:
    # Input : "Apple announces new AI System in California."
    res = []
    for raw in text.split():
        w = raw.strip(string.punctuation)
        if w and w.isalpha() and w != w.lower() and w[1:] == w[1:].lower():
            res.append(w)
    # Output: ['Apple', 'System', 'California']
    return res

# [VARIANT D] Chỉ lấy từ viết HOA TOÀN BỘ (>= 2 chữ cái, như AI, NLP, FPT)
def extract_all_caps_acronyms(text: str) -> list[str]:
    # Input : "I study NLP and AI at FPT." -> ['NLP', 'AI', 'FPT']
    return re.findall(r"\b[A-Z]{2,}\b", text)
```

---

### Nhóm 4: Lọc Từ, Stopwords, Truy Vấn Câu & Rút Gọn

```python
import re
from collections import Counter

# [GỐC - SP26] Loại stopwords cố định
def extract_keywords(sentence: str, stopwords: list[str]) -> list[str]:
    # Input : sentence = "AI is transforming the world!", stopwords = ['the', 'is']
    stop_set = {s.lower() for s in stopwords}
    cleaned = re.sub(r"[.,!?]", "", sentence.lower())
    # Output: ['ai', 'transforming', 'world']
    return [w for w in cleaned.split() if w not in stop_set]

# [VARIANT A] Tách đoạn văn thành các cụm dựa trên stop words làm dấu phân cách
def split_by_stop_words(text: str, stop_words: list[str]) -> list[str]:
    # Input : text = "AI and machine learning in healthcare", stop_words = ["and", "in"]
    pattern = r"\b(?:" + "|".join(re.escape(w) for w in stop_words) + r")\b"
    parts = re.split(pattern, text, flags=re.IGNORECASE)
    # Output: ['AI', 'machine learning', 'healthcare']
    return [p.strip(" .,!?:;") for p in parts if p.strip(" .,!?:;")]

# [VARIANT B] Giao hoặc hiệu với tập từ vựng (common_words / words_not_in_vocab)
def common_words(text: str | list[str], vocab: str | list[str]) -> list[str]:
    # Input : text = "a text and a vocabulary", vocab = "a vocabulary"
    w1 = set(text.split() if isinstance(text, str) else text)
    w2 = set(vocab.split() if isinstance(vocab, str) else vocab)
    # Output: ['a', 'vocabulary'] (muốn tìm từ CHƯA CÓ trong vocab thì đổi '&' thành '-')
    return sorted(w1 & w2)

# [GỐC - SU26] Tách câu & lọc câu chứa trọn vẹn query
def search_sentences(paragraph: str, query: str) -> list[str]:
    # Input : paragraph = "Python is popular. NLP uses Python! Is Java useful?", query = "python"
    sentences = [s.strip() for s in re.findall(r"[^.!?]+[.!?]?", paragraph) if s.strip()]
    pattern = re.compile(rf"\b{re.escape(query)}\b", re.IGNORECASE)
    # Output: ['Python is popular.', 'NLP uses Python!']
    return [s for s in sentences if pattern.search(s)]

# [VARIANT C] Lọc câu chứa TẤT CẢ các từ khóa trong queries (hoặc BẤT KỲ -> đổi all thành any)
def search_sentences_multi(paragraph: str, queries: list[str]) -> list[str]:
    # Input : paragraph = "Python NLP is fun. Python is fast.", queries = ["python", "nlp"]
    sentences = [s.strip() for s in re.findall(r"[^.!?]+[.!?]?", paragraph) if s.strip()]
    patterns = [re.compile(rf"\b{re.escape(q)}\b", re.IGNORECASE) for q in queries]
    # Output: ['Python NLP is fun.']
    return [s for s in sentences if all(p.search(s) for p in patterns)]

# [GỐC - SU26] Lọc theo Prefix (không phân biệt hoa thường, khử trùng, sort A-Z)
def match_prefix(words: list[str], prefix: str) -> list[str]:
    # Input : words = ['apple', 'Application', 'apply', 'banana', 'apple'], prefix = "app"
    p = prefix.lower()
    matched = list(dict.fromkeys(w for w in words if w.lower().startswith(p)))
    # Output: ['apple', 'Application', 'apply']
    # (Variant: lọc theo hậu tố dùng .endswith(p); lọc chứa chuỗi con dùng `p in w.lower()`)
    return sorted(matched, key=str.lower)

# [GỐC - SP26] Từ dài nhất mỗi câu (tie -> từ đầu; Variant ngắn nhất -> đổi max thành min)
def longest_word_per_sentence(text: str) -> list[str]:
    # Input : "AI is transforming industries. NLP is very powerful!"
    sentences = [s.strip() for s in re.split(r"[.!?]+", text) if s.strip()]
    result = []
    for s in sentences:
        words = re.findall(r"\b[A-Za-z0-9]+\b", s)
        if words:
            result.append(max(words, key=len))
    # Output: ['transforming', 'powerful']
    return result

# [VARIANT D] Rút gọn văn bản bằng cách bỏ n từ xuất hiện nhiều nhất
def shorten_text(text: str, n: int) -> str:
    # Input : text = "The cat and the dog chased the bird", n = 1
    words = re.findall(r"\b\w+\b", text)
    if not words or n <= 0:
        return " ".join(words)
    banned = {w for w, _ in Counter(w.lower() for w in words).most_common(n)}
    # Output: "cat and dog chased bird"
    return " ".join(w for w in words if w.lower() not in banned)
```

---

### Nhóm 5: Kiểm Tra Logic (`True` / `False`) & Mảng 2 Chiều

#### 5.1 Kiểm tra lặp, Spam, Câu hỏi lặp, Isogram / Pangram / Palindrome / Anagram
```python
import re
from collections import Counter

# [GỐC - SP26] Spam (có từ xuất hiện > 3 lần)
def is_spam(tweet: str, threshold: int = 3) -> bool:
    # Input : "Buy now buy now buy now buy now amazing deal" -> True
    words = re.findall(r"\b\w+\b", tweet.lower())
    return any(c > threshold for c in Counter(words).values())

# [GỐC - SP26] Hai câu có phân bố từ giống hệt nhau (ignore order/case/punctuation)
def are_identical_word_usage(s1: str, s2: str) -> bool:
    # Input : "AI will change the world" vs "the world will change AI" -> True
    w1 = re.findall(r"\b\w+\b", s1.lower())
    w2 = re.findall(r"\b\w+\b", s2.lower())
    return Counter(w1) == Counter(w2)

# [GỐC - SP26] Câu hỏi '?' bị lặp lại (Variant: bất kỳ câu nào lặp -> đổi r"[^.?!]+\?" thành r"[^.!?]+")
def has_repeated_questions(text: str) -> bool:
    # Input : "Where is the library? What time does it open? Where is the library?" -> True
    questions = [re.sub(r"\s+", " ", q.strip().lower()) for q in re.findall(r"[^.?!]+\?", text)]
    return len(questions) != len(set(questions))

# [GỐC - FA25] Isogram (không có chữ cái nào lặp lại)
def is_isogram(sentence: str) -> bool:
    # Input : "lamp" -> True | "learning" -> False
    letters = [ch.lower() for ch in sentence if ch.isalpha()]
    return len(letters) == len(set(letters))

# [VARIANT A] Pangram (chứa đủ cả 26 chữ cái a-z)
def is_pangram(sentence: str) -> bool:
    # Input : "The quick brown fox jumps over the lazy dog" -> True
    letters = {ch.lower() for ch in sentence if ch.isascii() and ch.isalpha()}
    return len(letters) == 26

# [VARIANT B] Palindrome (đối xứng xuôi ngược ở mức chữ cái/số)
def is_palindrome(sentence: str) -> bool:
    # Input : "A man, a plan, a canal: Panama" -> True
    chars = [ch.lower() for ch in sentence if ch.isalnum()]
    return chars == chars[::-1]

# [VARIANT C] Anagram (2 chuỗi tạo từ cùng tập chữ cái)
def is_anagram(s1: str, s2: str) -> bool:
    # Input : "Listen" vs "Silent" -> True
    c1 = Counter(ch.lower() for ch in s1 if ch.isalpha())
    c2 = Counter(ch.lower() for ch in s2 if ch.isalpha())
    return c1 == c2
```

#### 5.2 Validate định dạng (`IPv4`, `Password`) & Mảng 2D
```python
# [GỐC - SU26] IPv4 hợp lệ (4 octet nguyên 0..255)
def is_valid_ipv4(text: str, forbid_leading_zero: bool = False) -> bool:
    # Input : "192.168.1.25" -> True | "192.168.1.-5" -> False
    parts = text.strip().split(".")
    if len(parts) != 4:
        return False
    for p in parts:
        if not (p.isascii() and p.isdigit()) or not (0 <= int(p) <= 255):
            return False
        # [VARIANT A] Nếu đề cấm số 0 đứng đầu (vd "192.168.01.1" -> False)
        if forbid_leading_zero and len(p) > 1 and p[0] == "0":
            return False
    return True

# [VARIANT B] Kiểm tra Strong Password (len>=8, không space, hoa, thường, >=3 số, ký tự đặc biệt)
def is_valid_strong_password(password: str) -> bool:
    # Input : "NlpExam2026!" -> True | "Nlp Exam2026!" -> False
    if not password or len(password) < 8 or any(ch.isspace() for ch in password):
        return False
    return (
        any(ch.isupper() for ch in password)
        and any(ch.islower() for ch in password)
        and sum(ch.isdigit() for ch in password) >= 3
        and any(not ch.isalnum() for ch in password)
    )

# [GỐC - SP24] Mảng 2D word_vowels[l][v] (Variant đếm phụ âm: đổi `in vowels` thành `not in vowels`)
def build_word_vowels(words: list[str]) -> list[list[set[str]]]:
    # Input : ["cat", "dog", "code"]
    if not words:
        return []
    vowels = set("aeiou")
    items = [(len(w), sum(ch in vowels for ch in w.lower()), w) for w in words]
    max_l = max(l for l, _, _ in items)
    max_v = max(v for _, v, _ in items)
    # BẮT BUỘC dùng list comprehension (Cấm dùng *!)
    table = [[set() for _ in range(max_v + 1)] for _ in range(max_l + 1)]
    for l, v, w in items:
        table[l][v].add(w)
    # Output: table[3][1] == {'cat', 'dog'}, table[4][2] == {'code'}
    return table
```

---

### Nhóm 6: Quy Đổi Các Dạng NLTK / spaCy Sang 100% Pure Stdlib

```python
import re
from collections import Counter

# [Thay WordPunctTokenizer] Tách dấu câu thành token riêng
def split_punctuation(text: str) -> list[str]:
    # Input : "can't." -> ['can', "'", 't', '.']
    # [Variant giữ dấu nháy trong từ "can't"]: dùng r"[A-Za-z0-9']+|[^\w\s]+"
    return re.findall(r"\w+|[^\w\s]+", text)

# [Thay FreqDist] Lọc từ dài < max_len, sắp xếp giảm dần theo tần suất
def short_words_freqdist(text: str, max_len: int = 4) -> list[str]:
    # Input : "a a a is is on hello world" -> ['a', 'is', 'on']
    short_words = [w for w in re.findall(r"\b[a-zA-Z]+\b", text) if len(w) < max_len]
    return [w for w, _ in Counter(short_words).most_common()]

# [Thay spaCy PRON/PRP] Trích đại từ nhân xưng (loại đại từ sở hữu his, my, your...)
def extract_pronouns(text: str) -> list[str]:
    # Input : "John is happy. He told his mom. She was elated" -> ['He', 'She']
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
