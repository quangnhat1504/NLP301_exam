r"""
Đề SP26 Bộ D (nlp301c-sp26-no2-pe-re-400 / 6543) - Q2 (2 marks)

Remove all consecutive duplicate characters from a chatbot message (case-sensitive).
Example:
  Input:  "heyyy!!! I loooove NLP"
  Output: "hey! I love NLP"
"""


def remove_consecutive_chars(text: str) -> str:
    import re
    if not text:
        return ""
    return re.sub(r'(.)\1+', r'\1', text, flags=re.DOTALL)


if __name__ == "__main__":
    print(repr(remove_consecutive_chars("heyyy!!! I loooove NLP")))
