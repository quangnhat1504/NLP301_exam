r"""
Đề SP26 Bộ C (nlp301c-sp26-no2-pe-312 / 6397 / 6542) - Q1 (2 marks)

Write a program that extracts all email addresses from a given text (must contain @ and at least one . after @), preserving order.
Example:
  Input:  "Please contact us at support@fpt.com or admin@khoahoc.org for assistance."
  Output: ['support@fpt.com', 'admin@khoahoc.org']
"""


def extract_emails(text: str) -> list[str]:
    import re 
    if not text: 
      return []
    email = r'\b[a-zA-Z0-9._%+-]+@[a-zA-Z0-9-]+(?:\.[a-zA-Z0-9-]+)+\b'
    return re.findall(email, text)

if __name__ == "__main__":
    print(extract_emails("Please contact us at support@fpt.com or admin@khoahoc.org for assistance."))
