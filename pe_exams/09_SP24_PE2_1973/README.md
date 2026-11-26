# Đề SP24 PE2 (nlp301c-pe2-sp-2024-1973)

**Chủ đề:** Nationality->Country, spaCy Nouns, Common vocab, word_vowels[l][v]

**Cách chấm điểm bộ đề này:**
```powershell
cd pe_exams\09_SP24_PE2_1973
python test_exam.py
```

---

## Q1 (2 marks) — `convert_nationalities`
File: [`Q1.py`](./Q1.py)

Convert nationality adjectives like Canadian and Australian to the corresponding country nouns Canada and Australia.
Note: Handle whitespace like ' Canadian' in the sample input!
Example:
  Input:  ['Argentinian', 'Australian', ' Canadian']
  Output: ['Argentina', 'Australia', 'Canada']

---

## Q2 (2 marks) — `extract_nouns`
File: [`Q2.py`](./Q2.py)

Extract and return all nouns (both NOUN and PROPN) present in the text using spaCy (`en_core_web_sm`).
Example:
  Input:  "James works at Microsoft. She lives in Manchester and likes to play the flute."
  Output: ['James', 'Microsoft', 'Manchester', 'flute']

---

## Q3 (3 marks) — `common_words`
File: [`Q3.py`](./Q3.py)

Return the sorted list of unique words appearing in both `text` and `vocab` (each may be passed as str or list[str]).
Example:
  text  = 'a text and a vocabulary'
  vocab = 'a vocabulary'
  Output: ['a', 'vocabulary']

---

## Q4 (3 marks) — `build_word_vowels`
File: [`Q4.py`](./Q4.py)

Initialize a 2D array of sets `word_vowels[l][v]` where l is word length and v is the number of vowels (a, e, i, o, u).
Example:
  word_list = "Write code to initialize an array and process a list of words".split()

---
