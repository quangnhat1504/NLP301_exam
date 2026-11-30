r"""
Đề SU26 PE (nlp301c-su26-pe-1015) - Q3 (3 marks)

Write a program that counts how many words have each length. Ignore punctuation and display the result in ascending order of word length.
Example:
  Input:  "AI makes language processing easier"
  Output: {2: 1, 4: 1, 5: 1, 8: 1, 10: 1}
"""


import re
from collections import Counter

def word_length_counts(text: str) -> dict[int, int]:
    # Remove punctuation and split into words
    words = re.findall(r'[a-zA-Z]+', text)
    
    # Calculate lengths of each word
    lengths = [len(word) for word in words]
    
    # Count occurrences of each length
    length_counts = Counter(lengths)
    
    # Return as a regular dict sorted by keys (ascending order)
    return dict(sorted(length_counts.items()))


if __name__ == "__main__":
    print(word_length_counts("AI makes language processing easier"))
