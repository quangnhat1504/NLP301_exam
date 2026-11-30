r"""
Đề SP26 Bộ D (nlp301c-sp26-no2-pe-re-400 / 6543) - Q2 (2 marks)

Remove all consecutive duplicate characters from a chatbot message (case-sensitive).
Example:
  Input:  "heyyy!!! I loooove NLP"
  Output: "hey! I love NLP"
"""


def remove_consecutive_chars(text: str) -> str:
    if not text:
        return text
    
    result = [text[0]]  # Start with the first character
    
    for i in range(1, len(text)):
        if text[i] != text[i-1]:  # Only add if different from previous character
            result.append(text[i])
    
    return ''.join(result)


if __name__ == "__main__":
    print(repr(remove_consecutive_chars("heyyy!!! I loooove NLP")))
