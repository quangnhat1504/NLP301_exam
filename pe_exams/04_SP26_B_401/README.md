# Đề SP26 Bộ B (nlp301c-sp26-no1-pe-re-401)

**Chủ đề:** Clean system log digits, Unique bigrams, Forum $tags, Chatbot word usage

**Cách chấm điểm bộ đề này:**
```powershell
cd pe_exams\04_SP26_B_401
python test_exam.py
```

---

## Q1 (2 marks) — `clean_system_log`
File: [`Q1.py`](./Q1.py)

Write a program to process a system log message by removing all timestamps (digits) and returning a clean message.
- Remove all digits from the text
- Normalize spaces (no extra spaces between words)
Example:
  Input:  "Error404 occurred at 10:45 on server123"
  Output: "Error occurred at : on server"

---

## Q2 (2 marks) — `count_unique_bigrams`
File: [`Q2.py`](./Q2.py)

Write a program to compute the number of unique bigrams (two-word sequences) in a product description.
Example:
  Input:  "smart phone with smart features and smart design"
  Output: 7

---

## Q3 (3 marks) — `extract_forum_tags`
File: [`Q3.py`](./Q3.py)

Write a program to extract all forum tags from a post.
A tag starts with $ and is followed by letters only (no digits, no punctuation).
Example:
  Input:  "Discussing $AI and $MachineLearning in $2025 trends and $DataScience!"
  Output: ['$AI', '$MachineLearning', '$DataScience']

---

## Q4 (3 marks) — `are_identical_word_usage`
File: [`Q4.py`](./Q4.py)

Write a program that checks whether two chatbot responses are semantically identical in terms of word usage.
Ignore case, punctuation, and word order; compare based on word frequency.
Example:
  "AI will change the world" vs "the world will change AI" -> True
  "AI is powerful" vs "AI is very powerful" -> False

---
