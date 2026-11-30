r"""
Đề SP26 Bộ C (nlp301c-sp26-no2-pe-312 / 6397 / 6542) - Q2 (2 marks)

Analyze a movie review and return all unique positive words from ['good', 'great', 'excellent', 'amazing', 'fantastic'].
Ignore case, no duplicates, preserve order of appearance.
Example:
  Input:  "The movie was amazing and the acting was excellent. Amazing story!"
  Output: ['amazing', 'excellent']
"""


def extract_positive_words(review: str) -> list[str]:
    positive_words = ['good', 'great', 'excellent', 'amazing', 'fantastic']
    seen = set()
    result = []
    
    # Convert review to lowercase for case-insensitive comparison
    review_lower = review.lower()
    
    # Check each positive word in the order they appear in the original list
    # But we want to preserve their order of appearance in the text
    words_found = []
    
    for word in positive_words:
        if word in review_lower:
            words_found.append(word)
    
    # Now, we need to find the actual order of first appearance in text
    # Let's find positions of each found word and sort by position
    word_positions = []
    for word in words_found:
        pos = review_lower.find(word)
        word_positions.append((word, pos))
    
    # Sort by position and extract unique words preserving order
    word_positions.sort(key=lambda x: x[1])
    
    # Extract unique words in order
    seen = set()
    result = []
    for word, _ in word_positions:
        if word not in seen:
            result.append(word)
            seen.add(word)
    
    return result


if __name__ == "__main__":
    print(extract_positive_words("The movie was amazing and the acting was excellent. Amazing story!"))
