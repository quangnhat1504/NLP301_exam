r"""
Đề SU24 PE1 (nlp301c-su-2024-pe1-2632) - Q3 (3 marks)

Using spaCy (`en_core_web_sm`), extract named entities from `document` as a list of `(ent.text, ent.label_)`.
Sample: "Apple Inc. is an American multinational technology company. Its headquarters are in Cupertino, California."
"""


def extract_named_entities(document: str) -> list[tuple[str, str]]:
    import spacy
    if not document:
        return []
    nlp = spacy.load("en_core_web_sm")
    doc = nlp(document)
    return [(ent.text, ent.label_) for ent in doc.ents]


if __name__ == "__main__":
    print(extract_named_entities("Apple Inc. is an American multinational technology company. Its headquarters are in Cupertino, California."))
