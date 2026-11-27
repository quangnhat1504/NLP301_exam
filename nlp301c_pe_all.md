# Tổng Hợp & OCR Cận Cảnh Toàn Bộ Đề Thi PE Môn NLP301c

> Tài liệu này được OCR trực tiếp ở độ phân giải cao từ toàn bộ **37 tệp ảnh** và giải xuất nội dung từ **4 tệp RAR v5** (ngụy trang đuôi `.webp`) trong thư mục `NLP301c_PE/NLP301c_PE/`.
> Toàn bộ phần lặp lại tiêu đề hướng dẫn, lỗi OCR cũ và watermark đã được làm sạch.

---

## 1. Bản đồ & Phân loại 15 bộ đề PE

| Học kỳ | Thư mục nguồn | Nội dung thực tế | Nhóm đề trùng nội dung | Chủ đề câu hỏi (Q1 → Q4) |
| :--- | :--- | :--- | :--- | :--- |
| **SU26** | `nlp301c-su26-pe-1015` | 2 ảnh WEBP | Độc lập | Sentence case, Consecutive words, Word length counts, IPv4 validator |
| **SU26** | `nlp301c-su26-pe-re-1111` | 3 ảnh WEBP | Độc lập | Jaccard similarity, Term frequency, Search sentences (`\b`), Prefix matching |
| **SP26** | `nlp301c-sp26-no1-pe-303` | 3 ảnh WEBP + `q04_given.zip` (rỗng 22B) | Trùng với `6522` | Product review word freq, `@username`, Spam tweet (`>3`), Stopwords |
| **SP26** | `nlp301c-sp26-pe1-paper-1-6522` | 1 ảnh JPG (`2000x8486`) | Trùng với `303` | Product review word freq, `@username`, Spam tweet (`>3`), Stopwords |
| **SP26** | `nlp301c-sp26-no1-pe-re-401` | 3 ảnh WEBP | Độc lập | System log remove digits, Unique bigrams, `$tag`, Chatbot same word usage |
| **SP26** | `nlp301c-sp26-no2-pe-312` | 6 ảnh WEBP | Trùng với `6397`, `6542` | Email extraction, Positive movie words, Capitalized words, Repeated questions |
| **SP26** | `nlp301c-sp26-pe1-6397` | 1 ảnh JPG (`2000x8486`) | Trùng với `312`, `6542` | Email extraction, Positive movie words, Capitalized words, Repeated questions |
| **SP26** | `nlp301c-sp26-pe2-paper-1-6542` | 1 ảnh JPG (`2000x8486`) | Trùng với `312`, `6397` | Email extraction, Positive movie words, Capitalized words, Repeated questions |
| **SP26** | `nlp301c-sp26-no2-pe-re-400` | 3 ảnh WEBP | Trùng với `6543` | Count all-lowercase words, Consecutive duplicate chars, Job titles (`>=2` words), Longest word per sentence |
| **SP26** | `nlp301c-sp26-pe2-paper-2-6543` | 1 ảnh JPG (`2000x8486`) | Trùng với `400` | Count all-lowercase words, Consecutive duplicate chars, Job titles (`>=2` words), Longest word per sentence |
| **FA25** | `npl301c-f25-pe1-5691` | 4 ảnh WEBP + `q05.webp` (**RAR v5**) | Độc lập | Word freq dict, Long words (`>5`), Alnum with digit, Isogram + **Code giải Q1–Q4** |
| **SU24** | `nlp301c-su-2024-pe1-2632` | `q01.webp` (**RAR v5**) | Không có ảnh đề | **Code giải Q1–Q4** + `upper.txt`, `lower.txt` (Word list, File lowercase, spaCy NER, Sort sentence) |
| **SP24** | `nlp301c-pe2-sp-2024-1973` | 4 ảnh JPG + `q05.webp` (**RAR v5**) | Độc lập | Nationality -> Country, spaCy Nouns, Common vocab, `word_vowels[l][v]` + **2 bộ code giải** |
| **SP24** | `nlp301c-pe1-sp-2024-1904` | `q01.webp` (**RAR v5**) | Không có ảnh đề | **Code giải Q1–Q4** (`flowers` filter, First 3 words, `@fpt.edu.vn` email, Sort by freq) |
| **SU23** | `nlp301-pe2-su-2023-663` | 5 ảnh JPG | Độc lập | `percent(word, text)`, `WordPunctTokenizer`, Words `<4` + `FreqDist`, Pronoun resolution |

---

## 2. Quy chuẩn nộp bài chung trong phòng thi (NLP301c PE INSTRUCTIONS)

Mọi đề thi từ SU23 đến SU26 đều có trang hướng dẫn chuẩn ở đầu đề:

* **Chuẩn bị môi trường:**
  * Cài Python 3.8 trở lên và NLTK (`nltk-3.6.2`).
  * Tải collection `book` qua `import nltk; nltk.download()` (NLTK Downloader UI $\rightarrow$ tab `Collections` $\rightarrow$ `book` = *Everything used in the NLTK Book*).
* **Quy cách nộp bài (sai định dạng bị 0 điểm):**
  * Tạo thư mục theo mẫu: `YourName_YourRollNumber_NLP301c` (Ví dụ: Nguyễn Thế Hùng, MSSV `SE09234` $\rightarrow$ `HungNT_SE09234_NLP301c`).
  * Tạo các file riêng biệt: `Q1.py`, `Q2.py`, `Q3.py`, `Q4.py` đặt vào thư mục trên và nộp lên server.

---

## 3. Nội dung chi tiết từng đề thi (OCR Cận Cảnh)

### Đề SU26 — `nlp301c-su26-pe-1015`
*Nguồn ảnh:* `q01.webp` (Instructions), `q02.webp` (Q1–Q4)

#### Question 1: (2 marks)
Write a Python program that removes leading and trailing spaces, replaces multiple spaces with a single space, and converts the text to sentence case.
* **Requirements:** Implement the solution as a function and demonstrate it using the sample input.
* **Input:** A string
* **Desired Output:** A string
* **Example:**
  * **Input:** `"   nATURAL     LANGUAGE     PROCESSING is FUN."`
  * **Output:** `"Natural language processing is fun."`

#### Question 2: (2 marks)
Write a program that removes consecutive repeated words while preserving the original order. Comparison must be case-insensitive.
* **Requirements:** Implement the solution as a function and demonstrate it using the sample input.
* **Input:** A string
* **Desired Output:** A string
* **Example:**
  * **Input:** `"This this is is a simple simple simple test"`
  * **Output:** `"This is a simple test"`

#### Question 3: (3 marks)
Write a program that counts how many words have each length. Ignore punctuation and display the result in ascending order of word length.
* **Requirements:** Implement the solution as a function and demonstrate it using the sample input.
* **Input:** A string
* **Desired Output:** A list *(ghi chú: đề ghi chữ `A list` nhưng Output mẫu là dictionary)*
* **Example:**
  * **Input:** `"AI makes language processing easier"`
  * **Output:** `{2: 1, 4: 1, 5: 1, 8: 1, 10: 1}` *(Lưu ý typo của đề gốc: `"easier"` có 6 ký tự nên kết quả đúng toán học phải là `{2: 1, 5: 1, 6: 1, 8: 1, 10: 1}`)*

#### Question 4: (3 marks)
Write a program that determines whether a string is a valid IPv4 address. Every address must contain exactly four integer parts, each between 0 and 255.
* **Requirements:** Implement the solution as a function and demonstrate it using the sample input
* **Input:** A string containing text.
* **Desired Output:** Return `True` if there is a valid IPv4 address, otherwise `False`.
* **Example:**
  * **Input:** `"192.168.1.25"`
  * **Output:** `True`

---

### Đề SU26 (RE) — `nlp301c-su26-pe-re-1111`
*Nguồn ảnh:* `q01.webp` (Instructions), `q02.webp` (Q1–Q4), `q03.webp` (Q4 Example)

#### Question 1: (2 marks)
Write a program to calculate the Jaccard similarity between two sentences using unique lowercase words and ignoring punctuation. Round the result to two decimal places.
* **Requirements:** Implement the solution as a function and demonstrate it using the sample input.
* **Input:** two strings.
* **Desired Output:** real number with two decimal places.
* **Example:**
  * **Input:**
    * Sentence 1: `I love natural language processing`
    * Sentence 2: `I love language models`
  * **Output:** `0.50`

#### Question 2: (2 marks)
Write a program to compute the term frequency of every word as count divided by total word count. Ignore case and punctuation and display words alphabetically with two decimal places.
* **Requirements:** Implement the solution as a function and demonstrate it using the sample input.
* **Input:** A string containing text.
* **Desired Output:** A list. *(ghi chú: Output mẫu in từng dòng)*
* **Example:**
  * **Input:** `"Apple banana apple orange apple"`
  * **Output:**
    ```text
    apple: 0.60
    banana: 0.20
    orange: 0.20
    ```

#### Question 3: (3 marks)
Write a program to split a paragraph into sentences using period, question mark, or exclamation mark. Return all sentences containing a query word as a complete word, case-insensitively.
* **Requirements:** Implement the solution as a function and demonstrate it using the sample input.
* **Input:** A paragraph and a query.
* **Desired Output:** A list.
* **Example:**
  * **Input:**
    * Paragraph: `"Python is popular. NLP uses Python! Is Java useful?"`
    * Query: `"python"`
  * **Output:** `['Python is popular.', 'NLP uses Python!']`

#### Question 4: (3 marks)
Given a list of words and a prefix. Write a program that returns matching words alphabetically without duplicates. Matching must be case-insensitive.
* **Requirements:** Implement the solution as a function and demonstrate it using the sample input.
* **Input:** a list of words and a prefix
* **Desired Output:** a list of words
* **Example:**
  * **Input:**
    * Words: `['apple', 'Application', 'apply', 'banana', 'apple']`
    * Prefix: `app`
  * **Output:** `['apple', 'Application', 'apply']`

---

### Đề SP26 (Bộ A) — `nlp301c-sp26-no1-pe-303` & `nlp301c-sp26-pe1-paper-1-6522`
*Nguồn ảnh:* `303/q01..q03.webp` (`q04_given.zip` là tệp rỗng 22 bytes); `6522/q01.jpg` (cùng đề).

#### Question 1: (2 marks)
Write a program that analyzes a product review text and counts the frequency of each word.
* **Requirements:**
  * Ignore case differences.
  * Remove punctuation marks `(.,!?)`
  * Return the result as a dictionary sorted by word alphabetically.
* **Input:** A string containing a product review.
* **Desired Output:** A dictionary where:
  * `keys = lowercase words`
  * `values = number of occurrences`
* **Example:**
  * **Input:** `"This phone is great! This phone is fast, and this phone is reliable."`
  * **Output:** `{'and':1, 'fast':1, 'great':1, 'is':3, 'phone':3, 'reliable':1, 'this':3}`

#### Question 2: (2 marks)
Write a program that extracts all unique usernames mentioned in a chat message.
* **Rules:**
  * A username starts with `@`
  * Only letters and digits are allowed after `@`
  * The returned usernames should not include the `@` symbol
  * Preserve the order of appearance
  * Do not include duplicates
* **Input:** A string containing chat messages.
* **Desired Output:** A list of usernames.
* **Example:**
  * **Input:** `"Thanks @alice for the update. Please confirm with @bob and @alice tomorrow."`
  * **Output:** `['alice', 'bob']`

#### Question 3: (3 marks)
Write a program that determines whether a tweet is spam based on word repetition.
A tweet is considered spam if any word appears more than 3 times.
* **Requirements:**
  * Ignore case
  * Ignore punctuation
  * Words are separated by spaces
* **Input:** A string containing a tweet.
* **Desired Output:** `True` if the tweet is spam, otherwise `False`
* **Example:**
  * **Input:** `"Buy now buy now buy now buy now amazing deal"` $\rightarrow$ **Output:** `True`
  * **Input:** `"I love learning natural language processing"` $\rightarrow$ **Output:** `False`

#### Question 4: (3 marks)
Write a program that extracts keywords from a sentence by removing common stopwords.
* **Requirements:**
  1. Convert the text to lowercase.
  2. Remove punctuation marks `(.,!?)`.
  3. Split the sentence into words.
  4. Remove the following stopwords:
     `['the', 'is', 'and', 'in', 'on', 'at', 'to', 'a', 'an']`
  5. Return the remaining words in the order they appear.
* **Input:** A string containing the sentence.
* **Desired Output:** A list of keywords.
* **Example:**
  * **Input:** `"AI is transforming the world and creating opportunities in technology"`
    * **Output:** `['ai', 'transforming', 'world', 'creating', 'opportunities', 'technology']`
  * **Input:** `"The students are working on a project in natural language processing"`
    * **Output:** `['students', 'are', 'working', 'project', 'natural', 'language', 'processing']`

---

### Đề SP26 (Bộ B) — `nlp301c-sp26-no1-pe-re-401`
*Nguồn ảnh:* `q01.webp` (Instructions), `q02.webp` (Q1–Q3), `q03.webp` (Q3–Q4)

#### Question 1: (2 marks)
Write a program to process a **system log message** by removing all **timestamps (digits)** and returning a clean message.
* **Requirements:**
  * Remove all digits from the text
  * Normalize spaces (no extra spaces between words)
* **Input:** A string representing a system log.
* **Desired Output:** A cleaned string without digits.
* **Example:**
  * **Input:** `"Error404 occurred at 10:45 on server123"`
  * **Output:** `"Error occurred at : on server"` *(Chú ý khoảng trắng còn giữ hai bên dấu `:` khi xóa cụm `10` và `45` rồi gộp khoảng trắng)*

#### Question 2: (2 marks)
Write a program to compute the number of **unique bigrams (two-word sequences)** in a product description.
* **Input:** A string containing a product description.
* **Desired Output:** An integer representing the number of unique bigrams.
* **Example:**
  * **Input:** `"smart phone with smart features and smart design"`
  * **Output:** `7`
  * **Explanation (bigrams):** `smart phone`, `phone with`, `with smart`, `smart features`, `features and`, `and smart`, `smart design` $\rightarrow$ `unique = 7`

#### Question 3: (3 marks)
Write a program to extract all **forum tags** from a post.
A tag:
* starts with `$`
* followed by letters only (no digits, no punctuation)
* **Input:** A string containing a forum post.
* **Desired Output:** A list of valid tags in the order they appear.
* **Example:**
  * **Input:** `"Discussing $AI and $MachineLearning in $2025 trends and $DataScience!"`
  * **Output:** `['$AI', '$MachineLearning', '$DataScience']`

#### Question 4: (3 marks)
Write a program that checks whether two **chatbot responses are semantically identical in terms of word usage**.
* **Rules:**
  * Ignore case
  * Ignore punctuation
  * Ignore word order
  * Compare based on word frequency
* **Input:** Two strings (two sentences).
* **Desired Output:** `True` or `False`
* **Example:**
  * **Input:**
    * Sentence 1: `"AI will change the world"`
    * Sentence 2: `"the world will change AI"`
    * **Output:** `True`
  * **Input:**
    * Sentence 1: `"AI is powerful"`
    * Sentence 2: `"AI is very powerful"`
    * **Output:** `False`

---

### Đề SP26 (Bộ C) — `nlp301c-sp26-no2-pe-312` & `nlp301c-sp26-pe1-6397` & `nlp301c-sp26-pe2-paper-1-6542`
*Nguồn ảnh:* `312/q01..q06.webp`; `6397/q01.jpg`; `6542/q01.jpg` (cả 3 thư mục chứa cùng bộ đề).

#### Question 1: (2 marks)
Write a program that extracts all email addresses from a given text.
* **Rules:**
  * An email address must contain `@`
  * It must contain at least one `.` after `@`
  * Return the email addresses in the order they appear
* **Input:** A string containing text.
* **Desired Output:** A list of email addresses.
* **Example:**
  * **Input:** `"Please contact us at support@fpt.com or admin@khoahoc.org for assistance."`
  * **Output:** `['support@fpt.com', 'admin@khoahoc.org']`

#### Question 2: (2 marks)
Write a program that analyzes a movie review and returns all unique positive words.
Positive words list: `['good', 'great', 'excellent', 'amazing', 'fantastic']`
* **Requirements:**
  * Ignore case differences
  * Do not include duplicates
  * Preserve order of appearance
* **Input:** A string containing a movie review.
* **Desired Output:** A list of positive words found in the review.
* **Example:**
  * **Input:** `"The movie was amazing and the acting was excellent. Amazing story!"`
  * **Output:** `['amazing', 'excellent']`

#### Question 3: (3 marks)
Write a program that extracts all capitalized words from a news headline.
* **Rules:**
  * A capitalized word starts with an uppercase letter
  * The rest of the characters must be letters only
  * Return them in order of appearance
* **Input:** A string containing a news headline.
* **Desired Output:** A list of capitalized words.
* **Example:**
  * **Input:** `"Apple announces new AI System in California"`
  * **Output:** `['Apple', 'System', 'California']` *(Lưu ý rất quan trọng: dù rule ghi "rest of the characters must be letters only", từ `"AI"` gồm toàn chữ hoa bị loại khỏi output mẫu $\rightarrow$ đề ngụ ý chữ đầu hoa + các chữ còn lại viết thường `[A-Z][a-z]+`)*

#### Question 4: (3 marks)
Write a program that analyzes a chatbot conversation and determines whether the conversation contains repeated questions.
* **Rules:**
  * A repeated question is the same sentence ending with `'?'` appearing more than once
  * Ignore case differences
* **Input:** A string containing conversation text.
* **Desired Output:** Return `True` if there is a repeated question, otherwise `False`
* **Example:**
  * **Input:** `"Where is the library? What time does it open? Where is the library?"` $\rightarrow$ **Output:** `True`
  * **Input:** `"How are you? What is your name?"` $\rightarrow$ **Output:** `False`

---

### Đề SP26 (Bộ D) — `nlp301c-sp26-no2-pe-re-400` & `nlp301c-sp26-pe2-paper-2-6543`
*Nguồn ảnh:* `400/q01..q03.webp`; `6543/q01.jpg` (cùng bộ đề).

#### Question 1: (2 marks)
Write a program to count how many words in a **customer feedback** contain **all lowercase letters only**.
* **Input:** A string containing feedback text. *(Ảnh gốc in lặp: `A string containing the text. A string containing feedback text.`)*
* **Desired Output:** An integer representing the number of words written entirely in lowercase.
* **Example:**
  * **Input:** `"This product is amazing and works Perfectly."`
  * **Output:** `5` *(gồm: `product`, `is`, `amazing`, `and`, `works`)*

#### Question 2: (2 marks)
Write a program to remove all **consecutive duplicate characters** from a chatbot message.
* **Requirements:**
  * Case-sensitive
  * Only remove consecutive duplicates (not all duplicates)
* **Input:** A string containing chatbot text.
* **Desired Output:** A cleaned string.
* **Example:**
  * **Input:** `"heyyy!!! I loooove NLP"`
  * **Output:** `"hey! I love NLP"`

#### Question 3: (3 marks)
Write a program to extract all **valid job titles** from a recruitment post.
A valid job title:
* Starts with an uppercase letter
* Contains only letters and spaces
* Must be at least **2 words** long
* **Input:** A string containing a job posting.
* **Desired Output:** A list of job titles in order of appearance.
* **Example:**
  * **Input:** `"We are hiring Data Scientist and Software Engineer. Join our team as a Junior Developer!"`
  * **Output:** `['Data Scientist', 'Software Engineer', 'Junior Developer']`

#### Question 4: (3 marks)
Write a program to process **social media captions** and return the **longest word in each sentence**.
* **Rules:**
  * Sentences are separated by `.`, `!`, `?`
  * Ignore punctuation
  * If multiple longest words exist $\rightarrow$ return the first one
* **Input:** A paragraph string.
* **Desired Output:** A list of longest words (one per sentence).
* **Example:**
  * **Input:** `"AI is transforming industries. NLP is very powerful!"`
  * **Output:** `['transforming', 'powerful']`

---

### Đề FA25 — `npl301c-f25-pe1-5691`
*Nguồn:* `q01..q04.webp` (ảnh đề thi) + `q05.webp` (**RAR v5** chứa `NLP/Q1.py..Q4.py`).

#### Question 1: (2 marks)
Write a program that counts the frequency of each word in a given text (ignoring case) and prints the result as a dictionary sorted alphabetically by word.
* **Input:** A string containing the text.
* **Desired Output:** A dictionary where `keys = lowercase words`, `values = counts`, dictionary sorted alphabetically by keys.
* **Example:**
  * **Input:** `"Cat dog cat Bird DOG bird dog"`
  * **Output:** `{'bird': 2, 'cat': 2, 'dog': 3}`

#### Question 2: (2 marks)
Write a program that extracts all words longer than 5 characters from a text (case-insensitive) and prints them without duplicates, preserving the order of first appearance.
* **Input:** A string containing the text.
* **Desired Output:** A list of unique long words (`length > 5`).
* **Example:**
  * **Input:** `"machine learning is fun and machine learning improves skills"`
  * **Output:** `['machine', 'learning', 'improves', 'skills']`

#### Question 3: (3 marks)
Write a program that extracts all words that:
* contain at least one digit,
* contain only alphanumeric characters (no punctuation),
* and return them in the order they appear.
* **Input:** A string containing the text.
* **Desired Output:** A list of alphanumeric words containing digits.
* **Example:**
  * **Input:** `"I bought 2apples and 3bananas but item#4 was missing"`
  * **Output:** `['2apples', '3bananas']`

#### Question 4: (3 marks)
Write a program to check whether a given sentence is an **isogram** – a word or sentence where **no letter is repeated** (ignoring case and non-alphabetic characters).
* **Input:** A string containing the sentence.
* **Desired Output:** `True` or `False`
* **Example:**
  * **Input:** `"learning"` $\rightarrow$ **Output:** `False`
  * **Input:** `"lamp"` $\rightarrow$ **Output:** `True`

#### Bài giải kèm theo trong `q05.webp` (RAR v5):
<details>
<summary>Mở xem code giải mẫu NLP/Q1.py..Q4.py từ q05.webp</summary>

```python
# NLP/Q1.py
from collections import Counter

text = input().lower().split()
word_count = Counter(text)
sorted_dict = dict(sorted(word_count.items()))
print(sorted_dict)

# NLP/Q2.py
text = input().lower().split()
result = []

for word in text:
    if len(word) > 5 and word not in result:
        result.append(word)

print(result)

# NLP/Q3.py
text = input()
words = text.split()
result = [word for word in words if word.isalnum() and any(c.isdigit() for c in word)]
print(result)

# NLP/Q4.py
import re

text = input().lower()
letters = re.findall(r"[a-z]", text)

if len(letters) == len(set(letters)):
    print(True)
else:
    print(False)
```

</details>

---

### Đề SU24 PE1 — `nlp301c-su-2024-pe1-2632`
*Nguồn:* `q01.webp` (**RAR v5** — không có ảnh đề, chứa `NLP/Q1.py..Q4.py`, `upper.txt`, `lower.txt`).

<details>
<summary>Nội dung đầy đủ các file giải mẫu & dữ liệu trong q01.webp (RAR v5)</summary>

* `NLP/upper.txt`:
  ```text
     THIS IS A SAMPLE TEXT FILE.
     ALL LETTERS ARE UPPERCASE.
  ```
* `NLP/lower.txt`:
  ```text
     this is a sample text file.
     all letters are uppercase.
  ```

```python
# NLP/Q1.py — Tách câu thành danh sách từ bỏ dấu câu hai đầu
def sentence_to_word_list(sentence: str) -> list[str]:
    words = sentence.strip().split()
    cleaned_words = [word.strip(".,!?\"'") for word in words]
    return cleaned_words

# NLP/Q2.py — Đọc file upper.txt, chuyển chữ thường ghi ra lower.txt
def convert_to_lowercase(input_file: str, output_file: str) -> None:
    try:
        with open(input_file, "r") as infile:
            content = infile.read()
        lowercase_content = content.lower()
        with open(output_file, "w") as outfile:
            outfile.write(lowercase_content)
        print(f"Successfully converted {input_file} to lowercase and saved as {output_file}")
    except FileNotFoundError:
        print(f"Error: The input file '{input_file}' was not found.")
    except IOError as e:
        print(f"Error: An I/O error occurred: {e}")

# NLP/Q3.py — Trích xuất Named Entities (NER) bằng spaCy (en_core_web_sm)
def extract_named_entities(document: str) -> list[tuple[str, str]]:
    nlp = spacy.load("en_core_web_sm")
    doc = nlp(document)
    entities = [(ent.text, ent.label_) for ent in doc.ents]
    return entities
# Sample: "Apple Inc. is an American multinational technology company. Its headquarters are in Cupertino, California."

# NLP/Q4.py — Sắp xếp các từ trong câu theo thứ tự bảng chữ cái
def sort_sentence(sentence):
    words = sentence.split()
    sorted_words = sorted(words)
    sorted_sentence = " ".join(sorted_words)
    return sorted_sentence
```

</details>

---

### Đề SP24 PE2 — `nlp301c-pe2-sp-2024-1973`
*Nguồn:* `q01.jpg` (Instructions), `q02.jpg..q04.jpg` (Q1–Q4), `q05.webp` (**RAR v5** chứa `Solutions/1` & `Solutions/2`).

#### Question 1: (2 marks)
Write code to convert nationality adjectives like *Canadian* and *Australian* to the corresponding nouns *Canada* and *Australia*.
* **Example:**
  * **Input:** `['Argentinian', 'Australian', ' Canadian']` *(chú ý ảnh `q04.jpg` có khoảng trắng trước `Canadian`)*
  * **Output:** `['Argentina', 'Australia', 'Canada']`

#### Question 2: (2 marks)
Write a program to extract and print all the nouns present in the below text.
*Hint: using spacy package*
* **Example:**
  * **Input:** `"James works at Microsoft. She lives in Manchester and likes to play the flute."`
  * **Output:**
    ```text
    James
    Microsoft
    Manchester
    flute
    ```

#### Question 3: (3 marks)
Write a function that takes a text and a vocabulary as its arguments and returns the set of words that appear in the text and in the vocabulary. Both arguments can be represented as lists of strings.
* **Example:**
  * **Input:**
    * `text = 'a text and a vocabulary'` *(ảnh gốc thiếu dấu nháy đóng ở cuối dòng)*
    * `vocab = 'a vocabulary'`
  * **Output:** `['a', 'vocabulary']`

#### Question 4: (3 marks)
Write code to initialize a two-dimensional array of sets called `word_vowels` and process a list of words, adding each word to `word_vowels[l][v]` where `l` is the length of the word and `v` is the number of vowels it contains. Print `l` and `v`
* **Example:**
  * **Input:** `word_list = 'Write code to initialize an array and process a list of words'`
  * **Output:** *(bảng 2 cột in `l` và `v`, ảnh `q03.jpg` hiển thị phần đầu `5` / `1` của từ `'Write'`)*

#### Bài giải tham khảo trong `q05.webp` (RAR v5):
<details>
<summary>Mở xem Solutions/1 và Solutions/2 từ q05.webp (kèm lưu ý lỗi)</summary>

> ⚠️ **Lưu ý kiểm chứng:**
> * Trong `Solutions/1/Q2.txt`, code mẫu chỉ lọc `token.pos_ == "NOUN"` nên **bỏ sót** `James`, `Microsoft`, `Manchester` (thuộc nhãn `PROPN`). Để ra đúng Output của đề phải dùng `token.pos_ in ("NOUN", "PROPN")`.
> * Trong `Solutions/2/Q1.py`, code mẫu viết `countries.get(nationality, nationality)` (chưa `.strip()` phần tử `' Canadian'` có dấu cách đầu trong ảnh `q04.jpg`).

```python
# Solutions/2/Q1.py
def convert_to_country(nationalities):
    countries = {
        "Argentinian": "Argentina", "Australian": "Australia", "Canadian": "Canada",
        "American": "United States", "British": "United Kingdom", "Chinese": "China",
        "French": "France", "German": "Germany", "Indian": "India", "Italian": "Italy",
        "Japanese": "Japan", "Russian": "Russia", "Spanish": "Spain",
        "Vietnamese": "Vietnam", "Brazilian": "Brazil", "Mexican": "Mexico",
    }
    return [countries.get(nationality, nationality) for nationality in nationalities]

# Solutions/2/Q2.py (phiên bản NLTK POS tagger)
import nltk
nltk.download("punkt")
nltk.download("averaged_perceptron_tagger")
text = "James works at Microsoft. She lives in Manchester and like to play the flute."
for sentence in nltk.sent_tokenize(text):
    tokens = nltk.word_tokenize(sentence)
    tagged = nltk.pos_tag(tokens)
    for word, pos in tagged:
        if pos.startswith("NN"):
            print(word)

# Solutions/2/Q3.py
def find_common_words(text, vocabulary):
    text_words = set(text.split()) if isinstance(text, str) else set(w for line in text for w in line.split())
    vocab_words = vocabulary.split() if isinstance(vocabulary, str) else [w for line in vocabulary for w in line.split()]
    vocab_set = set(vocab_words)
    return list(text_words.intersection(vocab_set))

# Solutions/2/Q4.py
def count_vowels(word):
    return sum(1 for char in word.lower() if char in "aeiou")

def process_words(word_list):
    word_vowels = [[] for _ in range(max(len(word) for word in word_list) + 1)]
    print("Word length | Number of vowels")
    for word in word_list:
        l = len(word)
        v = count_vowels(word)
        if not word_vowels[l]:
            word_vowels[l] = [
                set() for _ in range(max(count_vowels(w) for w in word_list if len(w) == l) + 1)
            ]
        word_vowels[l][v].add(word)
        print(f"{l}    {v}")
```

</details>

---

### Đề SP24 PE1 — `nlp301c-pe1-sp-2024-1904`
*Nguồn:* `q01.webp` (**RAR v5** — không có ảnh đề, chứa `NLP301c_PE1_SP24_89588/Q1.py..Q4.py`).

<details>
<summary>Nội dung đầy đủ 4 file bài giải mẫu trong q01.webp (RAR v5)</summary>

```python
# Q1.py — Lọc từ kết thúc bằng 'lia' và dài hơn 8 ký tự
flowers = ['camellia', 'pendulum', 'petunias', 'begonia', 'dahlia', 'hostas', 'pelorism', 'paperwhite']

words_ending_with_lia = [word for word in flowers if word.endswith('lia')]
print(f"a. {words_ending_with_lia}")  # ['camellia', 'dahlia']

words_longer_than_eight = [word for word in flowers if len(word) > 8]
print(f"b. {words_longer_than_eight}")  # ['paperwhite']

# Q2.py — Lấy 3 từ đầu tiên trong câu
input_text = "She received the news of the discovery with equanimity"
desired_output = [word for word in input_text.split()[:3]]
print(desired_output)  # ['She', 'received', 'the']

# Q3.py — Trích xuất email có domain @fpt.edu.vn
import re

def extract_fpt_emails(text):
    pattern = r'\b[\w\.-]+@fpt\.edu\.vn\b'
    return re.findall(pattern, text)

input_text = "Please contact us at contact@fpt.edu.vn for further information. You can also give feedback at feedback@gmail.com"
print(extract_fpt_emails(input_text))  # ['contact@fpt.edu.vn']

# Q4.py — Sắp xếp các từ duy nhất theo tần suất xuất hiện tăng dần
def sort_by_frequency(words):
    freq_dict = {}
    for word in words:
        freq_dict[word] = freq_dict.get(word, 0) + 1
    sorted_freq = sorted(freq_dict.items(), key=lambda x: x[1])
    return [word for word, freq in sorted_freq]

# Sample: 10 'table' + 9 'chair' -> ['chair', 'table']
```

</details>

---

### Đề SU23 PE2 — `nlp301-pe2-su-2023-663`
*Nguồn ảnh:* `q01.jpg` (Instructions), `q02.jpg..q05.jpg` (Q1–Q4 + Biểu đồ `FreqDist`).

#### Question 1: (2 marks)
Define a function `percent(word, text)` that calculates how often a given word occurs in a text and expresses the result as a percentage.

#### Question 2: (2 marks)
Write a Python NLTK program to split all punctuation into separate tokens.
* **Sample Output:**
  * Original string:
    `Reset your password if you just can't remember your old one.`
  * Split all punctuation into separate tokens:
    `['Reset', 'your', 'password', 'if', 'you', 'just', 'can', "'", 't', 'remember', 'your', 'old', 'one', '.']`
    *(Ghi chú: ảnh `q03.jpg` in dấu `"""` do lỗi font Word của dấu nháy đơn `"'"`, dùng `WordPunctTokenizer().tokenize(text)` sẽ tách chuẩn thành `"'", 't'`)*

#### Question 3: (3 marks)
Write a program to find all words with number of the letters less than 4 in the given text. With the help of a frequency distribution (`FreqDist`), show these words in decreasing order of frequency.
* **Example:**
  * **Input:**
    `'He would also attend the opening ceremony for the construction of the U.S. Embassy complex in Cau Giay District, as well as meeting students, teachers and scientists at the Hanoi University of Science and Technology'`
  * **Output:**
    `['Cau', 'He', 'and', 'as', 'at', 'for', 'in', 'of', 'the']`
  * **Biểu đồ `FreqDist.plot()` kèm trong đề (`q03.jpg`, `q04.jpg`):**
    * `the`: 4, `of`: 2, `as`: 2, `and`: 2, `He`: 1, `for`: 1, `in`: 1, `Cau`: 1, `at`: 1.

#### Question 4: (3 marks)
Replace the pronouns in below text by the respective object names
* **Input:**
  `text=" My sister has a dog and she loves him"`
* **Desired Output:**
  ```text
  [My sister,she]
  [a dog ,him ]
  ```
