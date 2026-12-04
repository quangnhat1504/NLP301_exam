# 05. Dictionary (`dict`) & Module `collections` Cheat Sheet

> Lưu ý: Từ Python 3.7+, `dict` **giữ nguyên thứ tự chèn** (insertion order). Đây là lý do `list(dict.fromkeys(items))` khử trùng mà vẫn giữ đúng thứ tự!

---

## 1. Thao tác cơ bản với `dict`

```python
freq = {"nlp": 2, "ai": 1}

# .get(key, default): lấy giá trị an toàn, không có key trả về default (tránh KeyError!)
# Input : freq, key = "python", default = 0 -> Output: 0
val = freq.get("python", 0)

# .setdefault(key, default): nếu chưa có key thì gán key = default rồi trả về giá trị
# Rất tiện khi gom nhóm list/set: groups.setdefault(k, []).append(v)
# Input : {}, key = 3, val = "cat" -> Output: {3: ['cat']}
groups: dict[int, list[str]] = {}
groups.setdefault(3, []).append("cat")
groups.setdefault(3, []).append("dog")

# .keys(), .values(), .items()
# Input : {"nlp": 2, "ai": 1}
# Output: ['nlp', 'ai'] | [2, 1] | [('nlp', 2), ('ai', 1)]
ks = list(freq.keys())
vs = list(freq.values())
itms = list(freq.items())

# .pop(key[, default]): xóa key và trả về value; .update(other): cập nhật/gộp; d1 | d2 (Python 3.9+): gộp ra dict mới
# Input : {"a": 1} | {"b": 2} -> Output: {"a": 1, "b": 2}
merged = {"a": 1} | {"b": 2}
removed = merged.pop("a", None)  # removed = 1, merged = {"b": 2}
```

---

## 2. Khử trùng giữ thứ tự, Dict Comprehension & Sắp xếp `dict`

```python
# 1. dict.fromkeys(iterable[, value]): khử trùng lặp MÀ GIỮ NGUYÊN THỨ TỰ xuất hiện
# Input : ['apple', 'banana', 'apple', 'orange', 'banana']
# Output: ['apple', 'banana', 'orange']
unique_order = list(dict.fromkeys(["apple", "banana", "apple", "orange", "banana"]))

# 2. Dict comprehension: lọc hoặc biến đổi từ dict khác
# Input : {'a': 1, 'b': 3, 'c': 2}, điều kiện >= 2
# Output: {'b': 3, 'c': 2}
scores = {"a": 1, "b": 3, "c": 2}
high = {k: v for k, v in scores.items() if v >= 2}

# 3. Sắp xếp dict theo KEY tăng dần A-Z
# Input : {'banana': 2, 'apple': 3} -> Output: {'apple': 3, 'banana': 2}
by_key = dict(sorted({"banana": 2, "apple": 3}.items()))

# 4. Sắp xếp dict theo VALUE giảm dần, nếu hòa thì KEY tăng dần A-Z
# Input : {'b': 2, 'a': 3, 'c': 2} -> Output: {'a': 3, 'b': 2, 'c': 2}
by_val_desc = dict(sorted({"b": 2, "a": 3, "c": 2}.items(), key=lambda kv: (-kv[1], kv[0])))
```

---

## 3. `collections.Counter` & `collections.defaultdict`

```python
from collections import Counter, defaultdict

# Counter(iterable): tự đếm tần suất, truy cập key không tồn tại trả về 0 (không lỗi!)
# Input : ['cat', 'dog', 'cat', 'bird', 'cat']
# Output: Counter({'cat': 3, 'dog': 1, 'bird': 1})
c = Counter(["cat", "dog", "cat", "bird", "cat"])
missing = c["fish"]  # Output: 0

# .most_common([n]): trả về list tuple (item, count) giảm dần theo tần suất
# Input : c, n = 2 -> Output: [('cat', 3), ('dog', 1)]
top2 = c.most_common(2)

# .total() (Python 3.10+): tổng số lượng phần tử đã đếm
# Input : c -> Output: 5
total_items = c.total()

# .update(iterable): cộng dồn thêm vào Counter có sẵn
# Input : c + ['dog'] -> Output: c['dog'] == 2
c.update(["dog"])

# So sánh phân bố từ 2 câu (bất kể thứ tự): Counter(w1) == Counter(w2)
# Input : ['a', 'b', 'a'] vs ['a', 'a', 'b'] -> Output: True
same_dist = Counter(["a", "b", "a"]) == Counter(["a", "a", "b"])

# Phép toán giữa 2 Counter: giao (& -> min), hợp (| -> max), cộng (+)
# Input : Counter(a=3, b=1) & Counter(a=1, b=2) -> Output: Counter({'a': 1, 'b': 1})
overlap_cnt = Counter(a=3, b=1) & Counter(a=1, b=2)

# defaultdict(list / set / int): tự khởi tạo giá trị mặc định khi truy cập key mới
# Input : [("A", "apple"), ("A", "ant"), ("B", "bat")]
# Output: {'A': ['apple', 'ant'], 'B': ['bat']}
dd: defaultdict[str, list[str]] = defaultdict(list)
for k, v in [("A", "apple"), ("A", "ant"), ("B", "bat")]:
    dd[k].append(v)
```
