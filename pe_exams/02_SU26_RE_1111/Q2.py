r"""
Đề SU26 RE (nlp301c-su26-pe-re-1111) - Q2 (2 marks)

Write a program to compute the term frequency of every word as count divided by total word count. Ignore case and punctuation and display words alphabetically with two decimal places.
Example:
  Input:  "Apple banana apple orange apple"
  Output: ['apple: 0.60', 'banana: 0.20', 'orange: 0.20']
"""


import re
from collections import Counter

def term_frequency(text: str) -> list[str]:
    # Convert to lowercase and extract words (alphanumeric characters only)
    words = re.findall(r'[a-zA-Z]+', text.lower())
    
    # Handle empty input
    if not words:
        return []
    
    # Count occurrences of each word
    word_counts = Counter(words)
    
    # Calculate total word count
    total_words = len(words)
    
    # Calculate term frequencies and format results
    result = []
    for word in sorted(word_counts.keys()):
        frequency = word_counts[word] / total_words
        result.append(f"{word}: {frequency:.2f}")
    
    return result


if __name__ == "__main__":
    for item in term_frequency("Apple banana apple orange apple") or []: print(item)
