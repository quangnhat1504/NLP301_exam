# Đề SP26 Bộ C (nlp301c-sp26-no2-pe-312 / 6397 / 6542)

**Chủ đề:** Emails, Positive movie words, Capitalized words, Repeated questions

**Cách chấm điểm bộ đề này:**
```powershell
cd pe_exams\05_SP26_C_312_6397_6542
python test_exam.py
```

---

## Q1 (2 marks) — `extract_emails`
File: [`Q1.py`](./Q1.py)

Write a program that extracts all email addresses from a given text (must contain @ and at least one . after @), preserving order.
Example:
  Input:  "Please contact us at support@fpt.com or admin@khoahoc.org for assistance."
  Output: ['support@fpt.com', 'admin@khoahoc.org']

---

## Q2 (2 marks) — `extract_positive_words`
File: [`Q2.py`](./Q2.py)

Analyze a movie review and return all unique positive words from ['good', 'great', 'excellent', 'amazing', 'fantastic'].
Ignore case, no duplicates, preserve order of appearance.
Example:
  Input:  "The movie was amazing and the acting was excellent. Amazing story!"
  Output: ['amazing', 'excellent']

---

## Q3 (3 marks) — `extract_capitalized_words`
File: [`Q3.py`](./Q3.py)

Extract all capitalized words from a news headline (starts with uppercase letter, remaining letters lowercase as in sample output: 'AI' is excluded).
Example:
  Input:  "Apple announces new AI System in California"
  Output: ['Apple', 'System', 'California']

---

## Q4 (3 marks) — `has_repeated_questions`
File: [`Q4.py`](./Q4.py)

Determine whether a chatbot conversation contains repeated questions (same sentence ending with '?' appearing more than once, ignore case).
Example:
  "Where is the library? What time does it open? Where is the library?" -> True
  "How are you? What is your name?" -> False

---
