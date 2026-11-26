# Đề SP26 Bộ D (nlp301c-sp26-no2-pe-re-400 / 6543)

**Chủ đề:** Count lowercase words, Consecutive duplicate chars, Job titles, Longest word per sentence

**Cách chấm điểm bộ đề này:**
```powershell
cd pe_exams\06_SP26_D_400_6543
python test_exam.py
```

---

## Q1 (2 marks) — `count_lowercase_words`
File: [`Q1.py`](./Q1.py)

Count how many words in a customer feedback contain all lowercase letters only.
Example:
  Input:  "This product is amazing and works Perfectly."
  Output: 5

---

## Q2 (2 marks) — `remove_consecutive_chars`
File: [`Q2.py`](./Q2.py)

Remove all consecutive duplicate characters from a chatbot message (case-sensitive).
Example:
  Input:  "heyyy!!! I loooove NLP"
  Output: "hey! I love NLP"

---

## Q3 (3 marks) — `extract_job_titles`
File: [`Q3.py`](./Q3.py)

Extract all valid job titles from a recruitment post (starts with uppercase letter, contains only letters and spaces, at least 2 words long).
Example:
  Input:  "We are hiring Data Scientist and Software Engineer. Join our team as a Junior Developer!"
  Output: ['Data Scientist', 'Software Engineer', 'Junior Developer']

---

## Q4 (3 marks) — `longest_word_per_sentence`
File: [`Q4.py`](./Q4.py)

Process social media captions and return the longest word in each sentence.
Sentences are separated by '.', '!', '?'; ignore punctuation; if tie -> return the first one.
Example:
  Input:  "AI is transforming industries. NLP is very powerful!"
  Output: ['transforming', 'powerful']

---
