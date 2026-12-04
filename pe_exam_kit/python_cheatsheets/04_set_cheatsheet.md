# 04. Set (`set`) Cheat Sheet

> Lưu ý: `set` chứa các phần tử **không trùng lặp** (unique), **không có thứ tự cố định** và tra cứu `x in my_set` cực nhanh `O(1)`.  
> Bẫy khởi tạo rỗng: **`set()`** là tập hợp rỗng, còn **`{}`** là **dict rỗng**!

---

## 1. Thêm, Xóa & Cập nhật phần tử

```python
s = {"ai", "nlp"}
empty_set = set()  # KHÔNG viết {} vì {} là dict!

# .add(x): thêm 1 phần tử (nếu đã có thì không làm gì, trả về None)
# Input : {"ai", "nlp"}, x = "ml" -> Output: {"ai", "nlp", "ml"}
s.add("ml")

# .update(iterable): thêm nhiều phần tử từ list/tuple/set/str
# Input : s, ["dl", "ai"] -> Output: s có thêm "dl" ("ai" đã có nên không trùng)
s.update(["dl", "ai"])

# .remove(x) vs .discard(x):
# - .remove(x): xóa x, KHÔNG có sẽ văng KeyError!
# - .discard(x): xóa x, KHÔNG có vẫn chạy êm (an toàn hơn!)
# Input : s, x = "not_exist" -> Output: không lỗi
s.discard("not_exist")
s.remove("ml")

# .pop(): lấy và xóa 1 phần tử bất kỳ (set rỗng -> KeyError)
# .copy() / .clear()
s_copy = s.copy()
s_copy.clear()
```

---

## 2. Các phép toán Tập hợp (Rất hay ra trong Jaccard / Vocabulary)

```python
a = {"python", "nlp", "ai"}
b = {"python", "java", "ai"}

# Hợp (Union): a | b hoặc a.union(b) -> tất cả phần tử ở a hoặc b
# Input : a, b -> Output: {'python', 'nlp', 'ai', 'java'}
u = a | b

# Giao (Intersection): a & b hoặc a.intersection(b) -> phần tử chung của cả a và b
# Input : a, b -> Output: {'python', 'ai'}
inter = a & b

# Hiệu (Difference): a - b hoặc a.difference(b) -> có trong a NHƯNG KHÔNG có trong b
# Input : a, b -> Output: {'nlp'}
diff_a = a - b

# Hiệu đối xứng (Symmetric Difference): a ^ b -> chỉ nằm ở 1 trong 2 tập (bỏ phần chung)
# Input : a, b -> Output: {'nlp', 'java'}
sym_diff = a ^ b
```

---

## 3. Kiểm tra Tập con, Giao nhau & Độ duy nhất

```python
vowels = set("aeiou")  # {'a', 'e', 'i', 'o', 'u'}
sub = {"a", "e"}

# <= (.issubset) / >= (.issuperset): kiểm tra tập con / tập cha
# Input : sub = {'a', 'e'}, vowels -> Output: True | True
is_sub = sub <= vowels
is_sup = vowels >= sub

# .isdisjoint(other): True nếu 2 tập KHÔNG có phần tử chung nào (giao rỗng)
# Input : {'a', 'b'}, {'c', 'd'} -> Output: True
no_overlap = {"a", "b"}.isdisjoint({"c", "d"})

# MẸO KINH ĐIỂN: Kiểm tra một danh sách có phần tử bị lặp lại hay không (Isogram / Repeated Question)
# Input : letters = ['l', 'a', 'm', 'p'] -> len == len(set) -> True (không trùng)
# Input : letters = ['n', 'l', 'p', 'n'] -> len(4) != len(set(3)) -> False (có trùng)
is_all_unique = len(["l", "a", "m", "p"]) == len(set(["l", "a", "m", "p"]))

# Set comprehension: lọc nhanh tập ký tự ASCII chữ cái
# Input : "Hello, World! 2026" -> Output: {'h', 'e', 'l', 'o', 'w', 'r', 'd'}
unique_letters = {ch.lower() for ch in "Hello, World! 2026" if ch.isalpha()}
```
