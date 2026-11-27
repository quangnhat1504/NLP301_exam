r"""
Đề SP26 Bộ B (nlp301c-sp26-no1-pe-re-401) - Q1 (2 marks)

Write a program to process a system log message by removing all timestamps (digits) and returning a clean message.
- Remove all digits from the text
- Normalize spaces (no extra spaces between words)
Example:
  Input:  "Error404 occurred at 10:45 on server123"
  Output: "Error occurred at : on server"
"""


def clean_system_log(text: str) -> str:
  import re 
  pattern = r'[^\d]+'
  remove_digit = re.findall(pattern, text)
  clean_text = re.sub(r'\s+', " ", " ".join(remove_digit))
  return clean_text.strip()
if __name__ == "__main__":
    print(repr(clean_system_log("Error404 occurred at 10:45 on server123")))
