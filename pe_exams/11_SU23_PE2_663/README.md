# Đề SU23 PE2 (nlp301-pe2-su-2023-663)

**Chủ đề:** percent(word, text), WordPunctTokenizer, FreqDist <4, Pronoun pairs

**Cách chấm điểm bộ đề này:**
```powershell
cd pe_exams\11_SU23_PE2_663
python test_exam.py
```

---

## Q1 (2 marks) — `percent`
File: [`Q1.py`](./Q1.py)

Define a function `percent(word, text)` that calculates how often a given word occurs in a text and expresses the result as a percentage (rounded to 2 decimal places).
Example: word="the", text="the cat and the dog" -> 40.0

---

## Q2 (2 marks) — `split_punctuation`
File: [`Q2.py`](./Q2.py)

Write a Python NLTK program (WordPunctTokenizer) to split all punctuation into separate tokens.
Example:
  Input:  "Reset your password if you just can't remember your old one."
  Output: ['Reset', 'your', 'password', 'if', 'you', 'just', 'can', "'", 't', 'remember', 'your', 'old', 'one', '.']

---

## Q3 (3 marks) — `short_words_freqdist`
File: [`Q3.py`](./Q3.py)

Find all words with number of letters less than 4 in the given text and return them in decreasing order of frequency using `FreqDist`.
Example:
  Input: "He would also attend the opening ceremony for the construction of the U.S. Embassy complex in Cau Giay District, as well as meeting students, teachers and scientists at the Hanoi University of Science and Technology"
  Top frequent <4-char words: 'the' (4), 'of' (2), 'as' (2), 'and' (2), ...

---

## Q4 (3 marks) — `pair_pronouns_objects`
File: [`Q4.py`](./Q4.py)

Replace/pair the pronouns in the text with their respective object names.
Example:
  Input:  " My sister has a dog and she loves him"
  Desired pairs: [('My sister', 'she'), ('a dog', 'him')]

---
