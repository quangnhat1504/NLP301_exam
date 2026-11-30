r"""
Đề SU24 PE1 (nlp301c-su-2024-pe1-2632) - Q1 (2 marks)

Remove leading/trailing whitespace, split the sentence into words, and strip surrounding punctuation (.,!?"').
Example:
  Input:  "The quick brown fox jumps over the lazy dog"
  Output: ['The', 'quick', 'brown', 'fox', 'jumps', 'over', 'the', 'lazy', 'dog']
"""


import re

def sentence_to_word_list(sentence: str) -> list[str]:
    # Remove leading/trailing whitespace
    sentence = sentence.strip()
    
    # Split into words based on whitespace
    words = sentence.split()
    
    # Strip surrounding punctuation from each word
    cleaned_words = []
    for word in words:
        # Remove leading and trailing punctuation
        cleaned_word = re.sub(r'^[.,!?"\']+(.*?)[.,!?"\']+$', r'\1', word)
        # If the word is not empty after cleaning, add it to results
        if cleaned_word:
            cleaned_words.append(cleaned_word)
        else:
            # Handle case where word consists only of punctuation
            # In such cases, we want to keep the original word
            cleaned_words.append(word)
    
    return cleaned_words


if __name__ == "__main__":
    print(sentence_to_word_list("The quick brown fox jumps over the lazy dog"))
