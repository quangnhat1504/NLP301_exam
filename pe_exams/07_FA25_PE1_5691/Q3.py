r"""
Đề FA25 PE1 (npl301c-f25-pe1-5691) - Q3 (3 marks)

Extract all words that contain at least one digit, contain only alphanumeric characters (no punctuation), and return them in order of appearance.
Example:
  Input:  "I bought 2apples and 3bananas but item#4 was missing"
  Output: ['2apples', '3bananas']
"""


import re

def extract_alnum_with_digit(text: str) -> list[str]:
    # Split text into words using whitespace and punctuation as delimiters
    words = re.findall(r'[^\s]+', text)
    
    result = []
    for word in words:
        # Check if word contains only alphanumeric characters
        if word.isalnum():
            # Check if word contains at least one digit
            if any(char.isdigit() for char in word):
                result.append(word)
    
    return result


if __name__ == "__main__":
    print(extract_alnum_with_digit("I bought 2apples and 3bananas but item#4 was missing"))
