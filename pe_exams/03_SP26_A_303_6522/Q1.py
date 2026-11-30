r"""
Đề SP26 Bộ A (nlp301c-sp26-no1-pe-303 / 6522) - Q1 (2 marks)

Write a program that analyzes a product review text and counts the frequency of each word.
- Ignore case differences.
- Remove punctuation marks (.,!?)
- Return the result as a dictionary sorted by word alphabetically.
Example:
  Input:  "This phone is great! This phone is fast, and this phone is reliable."
  Output: {'and': 1, 'fast': 1, 'great': 1, 'is': 3, 'phone': 3, 'reliable': 1, 'this': 3}
"""


import re
from collections import Counter

def count_word_frequency(text: str) -> dict[str, int]:
    # Convert to lowercase
    text = text.lower()
    
    # Remove punctuation marks (.,!?)
    text = re.sub(r'[.,!?]', '', text)
    
    # Split into words
    words = text.split()
    
    # Count frequency of each word
    word_counts = Counter(words)
    
    # Sort by word alphabetically and return as dictionary
    return dict(sorted(word_counts.items()))


if __name__ == "__main__":
    print(count_word_frequency("This phone is great! This phone is fast, and this phone is reliable."))
