r"""
Đề SP26 Bộ A (nlp301c-sp26-no1-pe-303 / 6522) - Q2 (2 marks)

Write a program that extracts all unique usernames mentioned in a chat message.
- Starts with @; only letters and digits allowed after @
- Exclude '@' symbol, preserve order of appearance, no duplicates
Example:
  Input:  "Thanks @alice for the update. Please confirm with @bob and @alice tomorrow."
  Output: ['alice', 'bob']
"""


def extract_usernames(text: str) -> list[str]:
    import re
    if not text: 
      return []
    pattern = r'@([a-zA-Z0-9]+)\b'
    return list(dict.fromkeys(re.findall(pattern,text)))


if __name__ == "__main__":
    print(extract_usernames("Thanks @alice for the update. Please confirm with @bob and @alice tomorrow."))
