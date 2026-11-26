# Đề FA25 PE1 (npl301c-f25-pe1-5691)

**Chủ đề:** Word freq dict, Long words >5, Alnum with digit, Isogram

**Cách chấm điểm bộ đề này:**
```powershell
cd pe_exams\07_FA25_PE1_5691
python test_exam.py
```

---

## Q1 (2 marks) — `word_frequency`
File: [`Q1.py`](./Q1.py)

Count the frequency of each word in a given text (ignoring case) and return a dictionary sorted alphabetically by word.
Example:
  Input:  "Cat dog cat Bird DOG bird dog"
  Output: {'bird': 2, 'cat': 2, 'dog': 3}

---

## Q2 (2 marks) — `extract_long_words`
File: [`Q2.py`](./Q2.py)

Extract all words longer than 5 characters (case-insensitive) without duplicates, preserving order of first appearance.
Example:
  Input:  "machine learning is fun and machine learning improves skills"
  Output: ['machine', 'learning', 'improves', 'skills']

---

## Q3 (3 marks) — `extract_alnum_with_digit`
File: [`Q3.py`](./Q3.py)

Extract all words that contain at least one digit, contain only alphanumeric characters (no punctuation), and return them in order of appearance.
Example:
  Input:  "I bought 2apples and 3bananas but item#4 was missing"
  Output: ['2apples', '3bananas']

---

## Q4 (3 marks) — `is_isogram`
File: [`Q4.py`](./Q4.py)

Check whether a given sentence is an isogram (no letter is repeated, ignoring case and non-alphabetic characters).
Example:
  "learning" -> False
  "lamp"     -> True

---
