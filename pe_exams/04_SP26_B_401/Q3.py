r"""
Đề SP26 Bộ B (nlp301c-sp26-no1-pe-re-401) - Q3 (3 marks)

Write a program to extract all forum tags from a post.
A tag starts with $ and is followed by letters only (no digits, no punctuation).
Example:
  Input:  "Discussing $AI and $MachineLearning in $2025 trends and $DataScience!"
  Output: ['$AI', '$MachineLearning', '$DataScience']
"""


def extract_forum_tags(text: str) -> list[str]:
  import re 
  pattern = r'\$[a-zA-Z]+\b'
  words = re.findall(pattern, text)
  return words if words else []

if __name__ == "__main__":
    print(extract_forum_tags("Discussing $AI and $MachineLearning in $2025 trends and $DataScience!"))
