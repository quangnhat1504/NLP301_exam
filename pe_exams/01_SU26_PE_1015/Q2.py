r"""
Đề SU26 PE (nlp301c-su26-pe-1015) - Q2 (2 marks)

Write a program that removes consecutive repeated words while preserving the original order. Comparison must be case-insensitive.
Example:
  Input:  "This this is is a simple simple simple test"
  Output: "This is a simple test"
"""


def remove_consecutive_words(text: str) -> str:
    if not text:
        return ""
    
    words = text.split()
    if not words:
        return ""
    
    result = [words[0]]
    
    for i in range(1, len(words)):
        if words[i].lower() != words[i-1].lower():
            result.append(words[i])
    
    return " ".join(result)


if __name__ == "__main__":
    print(repr(remove_consecutive_words("This this is is a simple simple simple test")))
