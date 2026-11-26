# Đề SU26 RE (nlp301c-su26-pe-re-1111)

**Chủ đề:** Jaccard similarity, Term frequency, Search sentences, Prefix matching

**Cách chấm điểm bộ đề này:**
```powershell
cd pe_exams\02_SU26_RE_1111
python test_exam.py
```

---

## Q1 (2 marks) — `jaccard_similarity`
File: [`Q1.py`](./Q1.py)

Write a program to calculate the Jaccard similarity between two sentences using unique lowercase words and ignoring punctuation. Round the result to two decimal places.
Example:
  Sentence 1: "I love natural language processing"
  Sentence 2: "I love language models"
  Output: 0.50 (0.5)

---

## Q2 (2 marks) — `term_frequency`
File: [`Q2.py`](./Q2.py)

Write a program to compute the term frequency of every word as count divided by total word count. Ignore case and punctuation and display words alphabetically with two decimal places.
Example:
  Input:  "Apple banana apple orange apple"
  Output: ['apple: 0.60', 'banana: 0.20', 'orange: 0.20']

---

## Q3 (3 marks) — `search_sentences`
File: [`Q3.py`](./Q3.py)

Write a program to split a paragraph into sentences using period, question mark, or exclamation mark. Return all sentences containing a query word as a complete word, case-insensitively.
Example:
  Paragraph: "Python is popular. NLP uses Python! Is Java useful?"
  Query: "python"
  Output: ['Python is popular.', 'NLP uses Python!']

---

## Q4 (3 marks) — `match_prefix`
File: [`Q4.py`](./Q4.py)

Given a list of words and a prefix. Write a program that returns matching words alphabetically without duplicates. Matching must be case-insensitive.
Example:
  Words: ['apple', 'Application', 'apply', 'banana', 'apple']
  Prefix: "app"
  Output: ['apple', 'Application', 'apply']

---
