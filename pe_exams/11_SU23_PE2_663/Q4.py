r"""
Đề SU23 PE2 (nlp301-pe2-su-2023-663) - Q4 (3 marks)

Replace/pair the pronouns in the text with their respective object names.
Example:
  Input:  " My sister has a dog and she loves him"
  Desired pairs: [('My sister', 'she'), ('a dog', 'him')]
"""


def pair_pronouns_objects(text: str) -> list[tuple[str, str]]:
    import spacy
    if not text or not text.strip():
        return []
    nlp = spacy.load("en_core_web_sm")
    doc = nlp(text)
    noun_chunks = [nc for nc in doc.noun_chunks if nc.root.pos_ in ("NOUN", "PROPN")]
    pronouns = [
        t for t in doc
        if t.pos_ == "PRON" and t.morph.get("Person") == ["3"] and t.morph.get("Poss") != ["Yes"]
    ]
    used = set()
    pairs = []
    for pron in pronouns:
        p_num = pron.morph.get("Number")
        candidates = [
            nc for nc in noun_chunks
            if nc.end <= pron.i and nc not in used
            and (not p_num or not nc.root.morph.get("Number") or nc.root.morph.get("Number") == p_num)
        ]
        match = next((nc for nc in candidates if nc.root.dep_ == pron.dep_), None)
        if match is None and candidates:
            match = candidates[-1]
        if match is not None:
            used.add(match)
            pairs.append((match.text, pron.text))
    return pairs


if __name__ == "__main__":
    print(pair_pronouns_objects(" My sister has a dog and she loves him"))
