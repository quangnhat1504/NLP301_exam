r"""
Đề SP24 PE2 (nlp301c-pe2-sp-2024-1973) - Q2 (2 marks)

Extract and return all nouns (both NOUN and PROPN) present in the text using spaCy (`en_core_web_sm`).
Example:
  Input:  "James works at Microsoft. She lives in Manchester and likes to play the flute."
  Output: ['James', 'Microsoft', 'Manchester', 'flute']
"""


import spacy

# Load the spaCy English model
nlp = spacy.load("en_core_web_sm")

def extract_nouns(text: str) -> list[str]:
    # Process the text with spaCy
    doc = nlp(text)
    
    # Extract nouns (NOUN and PROPN) and return as a list
    nouns = []
    for token in doc:
        if token.pos_ == "NOUN" or token.pos_ == "PROPN":
            nouns.append(token.text)
    
    return nouns


if __name__ == "__main__":
    print(extract_nouns("James works at Microsoft. She lives in Manchester and likes to play the flute."))
