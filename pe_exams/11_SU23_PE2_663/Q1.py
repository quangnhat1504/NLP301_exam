r"""
Đề SU23 PE2 (nlp301-pe2-su-2023-663) - Q1 (2 marks)

Define a function `percent(word, text)` that calculates how often a given word occurs in a text and expresses the result as a percentage (rounded to 2 decimal places).
Example: word="the", text="the cat and the dog" -> 40.0
"""


def percent(word: str, text: str) -> float:
    # Convert both word and text to lowercase for case-insensitive comparison
    word = word.lower()
    text = text.lower()
    
    # Split text into words using whitespace and punctuation as delimiters
    import re
    words = re.findall(r'\b\w+\b', text)
    
    # Count occurrences of the word
    count = words.count(word)
    
    # Calculate percentage
    if len(words) == 0:
        return 0.0
    
    percentage = (count / len(words)) * 100
    
    # Round to 2 decimal places
    return round(percentage, 2)


if __name__ == "__main__":
    print(percent("the", "the cat and the dog"))
