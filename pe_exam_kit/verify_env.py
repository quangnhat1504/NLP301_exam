"""
NLP301c PE - Environment & Offline Resource Verifier
====================================================
Kiem tra day du moi truong truoc khi vao phong thi:
  1. Python >= 3.8
  2. NLTK + tat ca resource trong collection `book` + `punkt_tab` + `averaged_perceptron_tagger_eng` + `maxent_ne_chunker_tab`
  3. spaCy + model `en_core_web_sm`
  4. Chay smoke test offline (Tokenizer, POS, NER, WordNet, FreqDist, spaCy)
"""

from __future__ import annotations

import sys


REQUIRED_NLTK_RESOURCES = [
    ("tokenizers/punkt", "punkt"),
    ("tokenizers/punkt_tab", "punkt_tab"),
    ("corpora/stopwords", "stopwords"),
    ("corpora/wordnet", "wordnet"),
    ("corpora/omw-1.4", "omw-1.4"),
    ("corpora/gutenberg", "gutenberg"),
    ("corpora/brown", "brown"),
    ("corpora/inaugural", "inaugural"),
    ("corpora/nps_chat", "nps_chat"),
    ("corpora/webtext", "webtext"),
    ("corpora/treebank", "treebank"),
    ("corpora/words", "words"),
    ("corpora/names", "names"),
    ("taggers/averaged_perceptron_tagger", "averaged_perceptron_tagger"),
    ("taggers/averaged_perceptron_tagger_eng", "averaged_perceptron_tagger_eng"),
    ("chunkers/maxent_ne_chunker", "maxent_ne_chunker"),
    ("chunkers/maxent_ne_chunker_tab", "maxent_ne_chunker_tab"),
]


def main() -> int:
    print("=== NLP301c PE ENVIRONMENT CHECK ===")
    print(f"Python executable : {sys.executable}")
    print(f"Python version    : {sys.version.split()[0]}")
    if sys.version_info < (3, 8):
        print("[FAIL] Python must be >= 3.8")
        return 1

    # 1. NLTK check
    try:
        import nltk
        print(f"NLTK version      : {nltk.__version__}")
        print(f"NLTK data paths   : {nltk.data.path}")
    except Exception as exc:
        print(f"[FAIL] Cannot import nltk: {exc}")
        return 1

    missing = []
    for res_path, pkg_name in REQUIRED_NLTK_RESOURCES:
        try:
            nltk.data.find(res_path)
        except LookupError:
            try:
                nltk.data.find(f"{res_path}.zip")
            except LookupError:
                missing.append(pkg_name)

    if missing:
        print(f"[WARN] Missing NLTK resources: {missing}")
        print("       Run: python -c \"import nltk; nltk.download('book'); nltk.download('punkt_tab'); nltk.download('averaged_perceptron_tagger_eng'); nltk.download('maxent_ne_chunker_tab'); nltk.download('omw-1.4')\"")
    else:
        print("[PASS] All required NLTK resources found locally!")

    # 2. NLTK offline smoke test
    try:
        from nltk import FreqDist, pos_tag, word_tokenize
        from nltk.corpus import stopwords, wordnet
        from nltk.tokenize import WordPunctTokenizer

        assert WordPunctTokenizer().tokenize("can't.") == ["can", "'", "t", "."]
        tokens = word_tokenize("John works at Microsoft in Hanoi.")
        tags = pos_tag(tokens)
        assert len(tags) > 0
        assert "the" in set(stopwords.words("english"))
        assert len(wordnet.synsets("computer")) > 0
        assert FreqDist(["a", "a", "b"]).most_common(1)[0] == ("a", 2)
        print("[PASS] NLTK offline smoke tests (tokenize, WordPunct, POS, stopwords, WordNet, FreqDist)")
    except Exception as exc:
        print(f"[FAIL] NLTK smoke test failed: {exc}")
        return 1

    # 3. spaCy check
    try:
        import spacy
        nlp = spacy.load("en_core_web_sm")
        doc = nlp("Apple Inc. is in California. He loves her.")
        ents = [(e.text, e.label_) for e in doc.ents]
        prons = [t.text for t in doc if t.pos_ == "PRON" and t.tag_ == "PRP"]
        assert len(ents) > 0
        assert prons == ["He", "her"]
        print(f"[PASS] spaCy {spacy.__version__} + en_core_web_sm loaded offline! ents={ents}")
    except Exception as exc:
        print(f"[FAIL] spaCy / en_core_web_sm check failed: {exc}")
        return 1

    print("\n>>> ENVIRONMENT READY FOR NLP301c PE! <<<")
    return 0 if not missing else 2


if __name__ == "__main__":
    raise SystemExit(main())
