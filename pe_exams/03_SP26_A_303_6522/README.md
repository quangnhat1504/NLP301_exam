# Đề SP26 Bộ A (nlp301c-sp26-no1-pe-303 / 6522)

**Chủ đề:** Product review word freq, @usernames, Spam tweet, Stopwords keywords

**Cách chấm điểm bộ đề này:**
```powershell
cd pe_exams\03_SP26_A_303_6522
python test_exam.py
```

---

## Q1 (2 marks) — `count_word_frequency`
File: [`Q1.py`](./Q1.py)

Write a program that analyzes a product review text and counts the frequency of each word.
- Ignore case differences.
- Remove punctuation marks (.,!?)
- Return the result as a dictionary sorted by word alphabetically.
Example:
  Input:  "This phone is great! This phone is fast, and this phone is reliable."
  Output: {'and': 1, 'fast': 1, 'great': 1, 'is': 3, 'phone': 3, 'reliable': 1, 'this': 3}

---

## Q2 (2 marks) — `extract_usernames`
File: [`Q2.py`](./Q2.py)

Write a program that extracts all unique usernames mentioned in a chat message.
- Starts with @; only letters and digits allowed after @
- Exclude '@' symbol, preserve order of appearance, no duplicates
Example:
  Input:  "Thanks @alice for the update. Please confirm with @bob and @alice tomorrow."
  Output: ['alice', 'bob']

---

## Q3 (3 marks) — `is_spam`
File: [`Q3.py`](./Q3.py)

Write a program that determines whether a tweet is spam based on word repetition (> 3 times).
Ignore case and punctuation; words are separated by spaces.
Example:
  Input:  "Buy now buy now buy now buy now amazing deal" -> True
  Input:  "I love learning natural language processing" -> False

---

## Q4 (3 marks) — `extract_keywords`
File: [`Q4.py`](./Q4.py)

Write a program that extracts keywords from a sentence by removing common stopwords:
1. Convert to lowercase; 2. Remove (.,!?); 3. Split into words;
4. Remove ['the', 'is', 'and', 'in', 'on', 'at', 'to', 'a', 'an'];
5. Return remaining words in order of appearance.
Example:
  Input:  "AI is transforming the world and creating opportunities in technology"
  Output: ['ai', 'transforming', 'world', 'creating', 'opportunities', 'technology']

---
