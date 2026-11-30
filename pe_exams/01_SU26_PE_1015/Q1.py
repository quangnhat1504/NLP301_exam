r"""
Đề SU26 PE (nlp301c-su26-pe-1015) - Q1 (2 marks)

Write a Python program that removes leading and trailing spaces, replaces multiple spaces with a single space, and converts the text to sentence case.
Example:
  Input:  "   nATURAL     LANGUAGE     PROCESSING is FUN."
  Output: "Natural language processing is fun."
"""


import re

def normalize_sentence_case(text: str) -> str:
    # Remove leading and trailing spaces
    text = text.strip()
    
    # Replace multiple spaces with a single space
    text = re.sub(r'\s+', ' ', text)
    
    # Convert to sentence case (first letter uppercase, rest lowercase)
    if text:
        text = text[0].upper() + text[1:].lower()
    
    return text


if __name__ == "__main__":
    print(repr(normalize_sentence_case("   nATURAL     LANGUAGE     PROCESSING is FUN.")))
