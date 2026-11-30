r"""
Đề SP24 PE2 (nlp301c-pe2-sp-2024-1973) - Q2 (2 marks)

Extract and return all nouns (both NOUN and PROPN) present in the text using spaCy (`en_core_web_sm`).
Example:
  Input:  "James works at Microsoft. She lives in Manchester and likes to play the flute."
  Output: ['James', 'Microsoft', 'Manchester', 'flute']
"""


def extract_nouns(text: str) -> list[str]:
    import spacy
    if not text:
        return []
    nlp = spacy.load("en_core_web_sm")
    doc = nlp(text)
    return [token.text for token in doc if token.pos_ in ("NOUN", "PROPN")]



if __name__ == "__main__":
    print(extract_nouns("James works at Microsoft. She lives in Manchester and likes to play the flute."))
