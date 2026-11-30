r"""
Đề SP26 Bộ D (nlp301c-sp26-no2-pe-re-400 / 6543) - Q1 (2 marks)

Count how many words in a customer feedback contain all lowercase letters only.
Example:
  Input:  "This product is amazing and works Perfectly."
  Output: 5
"""


def count_lowercase_words(text: str) -> int:
    # Split the text into words
    words = text.split()
    
    # Count words that contain only lowercase letters
    count = 0
    for word in words:
        # Remove punctuation from the word for checking
        clean_word = ''.join(char for char in word if char.isalpha())
        
        # Check if the cleaned word is not empty and contains only lowercase letters
        if clean_word and clean_word.islower():
            count += 1
    
    return count


if __name__ == "__main__":
    print(count_lowercase_words("This product is amazing and works Perfectly."))
