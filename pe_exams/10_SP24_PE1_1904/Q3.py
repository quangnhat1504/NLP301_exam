r"""
Đề SP24 PE1 (nlp301c-pe1-sp-2024-1904) - Q3 (3 marks)

Extract only email addresses with the `fpt.edu.vn` domain.
Example:
  Input:  "Please contact us at contact@fpt.edu.vn for further information. You can also give feedback at feedback@gmail.com"
  Output: ['contact@fpt.edu.vn']
"""


def extract_fpt_emails(text: str) -> list[str]:
  import re
  pattern = r'\b[a-zA-Z0-9._%+-]+@fpt\.edu\.vn\b'
  fpt_email = re.findall(pattern, text)
  return fpt_email

if __name__ == "__main__":
    print(extract_fpt_emails("Please contact us at contact@fpt.edu.vn for further information. You can also give feedback at feedback@gmail.com"))
