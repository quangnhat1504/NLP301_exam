"""
Nhóm 6: Phòng thủ NLTK & spaCy (cho đề kiểu SU23 / SP24)
"""
from typing import Optional

# 6A. Tách toàn bộ dấu câu thành token riêng bằng NLTK (SU23)
def tokenize_wordpunct(text: str) -> list[str]:
    from nltk.tokenize import WordPunctTokenizer
    tokens = WordPunctTokenizer().tokenize(text)
    return tokens

# 6B. Đếm tần suất & sắp xếp giảm dần bằng NLTK FreqDist (SU23)
def get_top_words_freqdist(words: list[str], k: Optional[int] = None) -> list[str]:
    from nltk import FreqDist
    fdist = FreqDist(words)
    if k is not None:
        return [w for w, _ in fdist.most_common(k)]
    return [w for w, _ in fdist.most_common()]

# 6C. Trích xuất toàn bộ danh từ bằng spaCy (SP24)
def extract_nouns_spacy(text: str, model: str = "en_core_web_sm") -> list[str]:
    import spacy
    nlp = spacy.load(model)
    doc = nlp(text)
    return [token.text for token in doc if token.pos_ in ("NOUN", "PROPN")]


if __name__ == "__main__":
    print("--- Demo Nhóm 6 ---")
    sample_text = "Hello, world! Welcome to NLP301 exam at FPT University."
    
    try:
        tokens = tokenize_wordpunct(sample_text)
        print("6A tokenize_wordpunct:", tokens)
        print("6B get_top_words_freqdist:", get_top_words_freqdist(tokens, k=3))
    except ImportError as e:
        print("NLTK not installed:", e)

    try:
        nouns = extract_nouns_spacy(sample_text)
        print("6C extract_nouns_spacy:", nouns)
    except (ImportError, OSError) as e:
        print("spaCy / en_core_web_sm not installed:", e)
