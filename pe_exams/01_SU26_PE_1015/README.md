# Đề SU26 PE (nlp301c-su26-pe-1015)

**Chủ đề:** Sentence case, Consecutive words, Word length counts, IPv4 validator

**Cách chấm điểm bộ đề này:**
```powershell
cd pe_exams\01_SU26_PE_1015
python test_exam.py
```

---

## Q1 (2 marks) — `normalize_sentence_case`
File: [`Q1.py`](./Q1.py)

Write a Python program that removes leading and trailing spaces, replaces multiple spaces with a single space, and converts the text to sentence case.
Example:
  Input:  "   nATURAL     LANGUAGE     PROCESSING is FUN."
  Output: "Natural language processing is fun."

---

## Q2 (2 marks) — `remove_consecutive_words`
File: [`Q2.py`](./Q2.py)

Write a program that removes consecutive repeated words while preserving the original order. Comparison must be case-insensitive.
Example:
  Input:  "This this is is a simple simple simple test"
  Output: "This is a simple test"

---

## Q3 (3 marks) — `word_length_counts`
File: [`Q3.py`](./Q3.py)

Write a program that counts how many words have each length. Ignore punctuation and display the result in ascending order of word length.
Example:
  Input:  "AI makes language processing easier"
  Output: {2: 1, 4: 1, 5: 1, 8: 1, 10: 1}

---

## Q4 (3 marks) — `is_valid_ipv4`
File: [`Q4.py`](./Q4.py)

Write a program that determines whether a string is a valid IPv4 address. Every address must contain exactly four integer parts, each between 0 and 255.
Example:
  Input:  "192.168.1.25"
  Output: True

---
