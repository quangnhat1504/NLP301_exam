"""Chấm điểm tự động cho Đề SU26 RE (nlp301c-su26-pe-re-1111) (Thang 10 điểm)."""
import importlib.util
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

def load_mod(name):
    path = os.path.join(BASE_DIR, f'{name}.py')
    spec = importlib.util.spec_from_file_location(f'{os.path.basename(BASE_DIR)}_{name}', path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

print(">>> CHẤM ĐỀ: Đề SU26 RE (nlp301c-su26-pe-re-1111) <<<\n")
score = 0

# Test Q1: jaccard_similarity (2 marks)
try:
    mod = load_mod('Q1')
    jaccard_similarity = getattr(mod, 'jaccard_similarity')
    assert jaccard_similarity("I love natural language processing", "I love language models") == 0.5
    assert jaccard_similarity("Apple orange", "orange banana") == 0.33
    assert jaccard_similarity("   !!!", "???") == 0.0
    assert jaccard_similarity("", "") == 0.0
    score += 2
    print('[PASS] Q1 (+2 marks): jaccard_similarity')
except Exception as e:
    print('[FAIL] Q1 (0/2 marks): jaccard_similarity ->', e)

# Test Q2: term_frequency (2 marks)
try:
    mod = load_mod('Q2')
    term_frequency = getattr(mod, 'term_frequency')
    assert term_frequency("Apple banana apple orange apple") == ["apple: 0.60", "banana: 0.20", "orange: 0.20"]
    assert term_frequency("") == []
    score += 2
    print('[PASS] Q2 (+2 marks): term_frequency')
except Exception as e:
    print('[FAIL] Q2 (0/2 marks): term_frequency ->', e)

# Test Q3: search_sentences (3 marks)
try:
    mod = load_mod('Q3')
    search_sentences = getattr(mod, 'search_sentences')
    assert search_sentences("Python is popular. NLP uses Python! Is Java useful?", "python") == ["Python is popular.", "NLP uses Python!"]
    assert search_sentences("I like Pythonic code.", "python") == []
    score += 3
    print('[PASS] Q3 (+3 marks): search_sentences')
except Exception as e:
    print('[FAIL] Q3 (0/3 marks): search_sentences ->', e)

# Test Q4: match_prefix (3 marks)
try:
    mod = load_mod('Q4')
    match_prefix = getattr(mod, 'match_prefix')
    assert match_prefix(["apple", "Application", "apply", "banana", "apple"], "app") == ["apple", "Application", "apply"]
    assert match_prefix(["apply", "Application", "apple"], "app") == ["apple", "Application", "apply"]
    assert match_prefix(["cat", "dog"], "z") == []
    score += 3
    print('[PASS] Q4 (+3 marks): match_prefix')
except Exception as e:
    print('[FAIL] Q4 (0/3 marks): match_prefix ->', e)

print(f"\n>>> TỔNG ĐIỂM: {score} / 10 <<<")