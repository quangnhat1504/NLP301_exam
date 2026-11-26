# Đề SP24 PE1 (nlp301c-pe1-sp-2024-1904)

**Chủ đề:** Filter flowers list, First 3 words, @fpt.edu.vn emails, Sort by freq

**Cách chấm điểm bộ đề này:**
```powershell
cd pe_exams\10_SP24_PE1_1904
python test_exam.py
```

---

## Q1 (2 marks) — `filter_flowers`
File: [`Q1.py`](./Q1.py)

Given a list of flower names, return a tuple `(ending_with_lia, longer_than_8)`.
Sample input: ['camellia', 'pendulum', 'petunias', 'begonia', 'dahlia', 'hostas', 'pelorism', 'paperwhite']
Expected: (['camellia', 'dahlia'], ['paperwhite'])

---

## Q2 (2 marks) — `first_three_words`
File: [`Q2.py`](./Q2.py)

Extract the first 3 words from the given sentence.
Example:
  Input:  "She received the news of the discovery with equanimity"
  Output: ['She', 'received', 'the']

---

## Q3 (3 marks) — `extract_fpt_emails`
File: [`Q3.py`](./Q3.py)

Extract only email addresses with the `fpt.edu.vn` domain.
Example:
  Input:  "Please contact us at contact@fpt.edu.vn for further information. You can also give feedback at feedback@gmail.com"
  Output: ['contact@fpt.edu.vn']

---

## Q4 (3 marks) — `sort_by_frequency`
File: [`Q4.py`](./Q4.py)

Sort unique words in ascending order of their frequency.
Example: 10 occurrences of 'table' and 9 occurrences of 'chair' -> ['chair', 'table']

---
