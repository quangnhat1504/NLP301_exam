r"""
Đề SP26 Bộ C (nlp301c-sp26-no2-pe-312 / 6397 / 6542) - Q3 (3 marks)

Extract all capitalized words from a news headline (starts with uppercase letter, remaining letters lowercase as in sample output: 'AI' is excluded).
Example:
  Input:  "Apple announces new AI System in California"
  Output: ['Apple', 'System', 'California']
"""


def extract_capitalized_words(headline: str) -> list[str]:
    if not headline:
        return []
    
    words = headline.split()
    capitalized_words = []
    
    for word in words:
        # Check if word starts with uppercase letter
        if word and word[0].isupper():
            # Check if all remaining letters are lowercase
            if word[1:].islower() or len(word) == 1:
                capitalized_words.append(word)
    
    return capitalized_words


if __name__ == "__main__":
    print(extract_capitalized_words("Apple announces new AI System in California"))
