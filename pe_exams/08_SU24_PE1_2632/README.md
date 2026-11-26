# Đề SU24 PE1 (nlp301c-su-2024-pe1-2632)

**Chủ đề:** Word list cleanup, File upper->lower, spaCy NER, Sort sentence

**Cách chấm điểm bộ đề này:**
```powershell
cd pe_exams\08_SU24_PE1_2632
python test_exam.py
```

---

## Q1 (2 marks) — `sentence_to_word_list`
File: [`Q1.py`](./Q1.py)

Remove leading/trailing whitespace, split the sentence into words, and strip surrounding punctuation (.,!?"').
Example:
  Input:  "The quick brown fox jumps over the lazy dog"
  Output: ['The', 'quick', 'brown', 'fox', 'jumps', 'over', 'the', 'lazy', 'dog']

---

## Q2 (2 marks) — `convert_to_lowercase`
File: [`Q2.py`](./Q2.py)

Read content from `input_file` (e.g. upper.txt), convert it to lowercase, and write it to `output_file` (e.g. lower.txt).

---

## Q3 (3 marks) — `extract_named_entities`
File: [`Q3.py`](./Q3.py)

Using spaCy (`en_core_web_sm`), extract named entities from `document` as a list of `(ent.text, ent.label_)`.
Sample: "Apple Inc. is an American multinational technology company. Its headquarters are in Cupertino, California."

---

## Q4 (3 marks) — `sort_sentence`
File: [`Q4.py`](./Q4.py)

Sort all words in a sentence alphabetically and join them back with spaces.
Example:
  Input:  "the quick brown fox jumps over the lazy dog"
  Output: "brown dog fox jumps lazy over quick the the"

---
