# 03. Tuple (`tuple`) Cheat Sheet

> Lưu ý: `tuple` là **immutable** (bất biến, nhẹ và nhanh hơn `list`). Nhờ bất biến, `tuple` có thể làm **key trong `dict`** hoặc **phần tử trong `set`** (cực kỳ quan trọng cho Bigram, N-gram, cặp `(word, tag)`).

---

## 1. Khởi tạo, Bẫy 1 phần tử & Methods của `tuple`

```python
# BẪY KINH ĐIỂN: Tuple 1 phần tử BẮT BUỘC phải có dấu phẩy `,` ở cuối!
not_a_tuple = ("nlp")     # Đây là str!
one_tuple = ("nlp",)      # Đây mới là tuple 1 phần tử: ('nlp',)
empty_tuple = ()          # Tuple rỗng: ()

t = ("a", "b", "a", "c")

# .count(x): đếm số lần x xuất hiện trong tuple
# Input : ("a", "b", "a", "c"), x = "a" -> Output: 2
cnt = t.count("a")

# .index(x): trả về vị trí đầu tiên của x (không có -> ValueError!)
# Input : ("a", "b", "a", "c"), x = "b" -> Output: 1
idx = t.index("b")

# Indexing & Slicing giống hệt list
# Input : ("a", "b", "a", "c") -> Output: "c" | ('b', 'a')
last_item = t[-1]
sub_tuple = t[1:3]
```

---

## 2. Packing / Unpacking & Swap biến

```python
# Unpacking chuẩn
# Input : ("Apple Inc.", "ORG") -> Output: text = "Apple Inc.", label = "ORG"
ent = ("Apple Inc.", "ORG")
text, label = ent

# Starred unpacking (*rest): gom phần còn lại thành list
# Input : (10, 20, 30, 40) -> Output: head = 10, middle = [20, 30], tail = 40
head, *middle, tail = (10, 20, 30, 40)

# Swap 2 giá trị không cần biến tạm (rất gọn khi đổi từ đầu/cuối câu)
# Input : words = ["first", "mid", "last"] -> Output: ["last", "mid", "first"]
words = ["first", "mid", "last"]
words[0], words[-1] = words[-1], words[0]
```

---

## 3. Ứng dụng `tuple` trong NLP & PE (`zip`, Bigram, Multi-key Sort)

```python
from collections import Counter

# 1. Tạo Bigrams / N-grams bằng zip() -> mỗi bigram là 1 tuple (w1, w2)
# Vì tuple là hashable nên đưa trực tiếp vào set() hoặc Counter() được!
# Input : ['i', 'love', 'nlp', 'i', 'love']
# Output: {('i', 'love'), ('love', 'nlp'), ('nlp', 'i')}
tokens = ["i", "love", "nlp", "i", "love"]
unique_bigrams = set(zip(tokens, tokens[1:]))
bigram_counts = Counter(zip(tokens, tokens[1:]))

# 2. Tuple làm key của dict (ví dụ: (word, label) trong Sentiment / Naive Bayes)
# Input : [("happy", 1), ("happy", 1), ("sad", 0)]
# Output: {('happy', 1): 2, ('sad', 0): 1}
word_label_freq = Counter([("happy", 1), ("happy", 1), ("sad", 0)])

# 3. Tuple dùng để so sánh & sắp xếp đa tiêu chí (Multi-key sorting)
# Quy tắc Python: so sánh phần tử 0 trước; nếu bằng nhau mới so sánh phần tử 1...
# Input : [('b', 2), ('a', 3), ('c', 2)]
# Yêu cầu: tần suất GIẢM DẦN, nếu bằng nhau xếp chữ cái A-Z
# Output: [('a', 3), ('b', 2), ('c', 2)]
pairs = [("b", 2), ("a", 3), ("c", 2)]
sorted_pairs = sorted(pairs, key=lambda item: (-item[1], item[0]))
```
