r"""
Đề FA25 PE1 (npl301c-f25-pe1-5691) - Q2 (2 marks)

Extract all words longer than 5 characters (case-insensitive) without duplicates, preserving order of first appearance.
Example:
  Input:  "machine learning is fun and machine learning improves skills"
  Output: ['machine', 'learning', 'improves', 'skills']
"""


def extract_long_words(text: str) -> list[str]:
    if not text:
        return []
    
    # Split the text into words and convert to lowercase for case-insensitive comparison
    words = text.lower().split()
    
    # Use a set to track seen words (case-insensitive)
    seen = set()
    result = []
    
    for word in words:
        # Remove punctuation from the word for length check
        clean_word = ''.join(char for char in word if char.isalnum())
        
        # Check if word is longer than 5 characters and not already seen
        if len(clean_word) > 5 and clean_word not in seen:
            result.append(word)  # Add original word (with punctuation) to result
            seen.add(clean_word)
    
    return result


if __name__ == "__main__":
    print(extract_long_words("machine learning is fun and machine learning improves skills"))
