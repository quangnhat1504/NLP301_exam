"""Chấm điểm tự động cho Đề SP24 PE2 (nlp301c-pe2-sp-2024-1973) (Thang 10 điểm)."""
import importlib.util
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

def load_mod(name):
    path = os.path.join(BASE_DIR, f'{name}.py')
    spec = importlib.util.spec_from_file_location(f'{os.path.basename(BASE_DIR)}_{name}', path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

print(">>> CHẤM ĐỀ: Đề SP24 PE2 (nlp301c-pe2-sp-2024-1973) <<<\n")
score = 0

# Test Q1: convert_nationalities (2 marks)
try:
    mod = load_mod('Q1')
    convert_nationalities = getattr(mod, 'convert_nationalities')
    assert convert_nationalities(["Argentinian", "Australian", " Canadian"]) == ["Argentina", "Australia", "Canada"]
    score += 2
    print('[PASS] Q1 (+2 marks): convert_nationalities')
except Exception as e:
    print('[FAIL] Q1 (0/2 marks): convert_nationalities ->', e)

# Test Q2: extract_nouns (2 marks)
try:
    mod = load_mod('Q2')
    extract_nouns = getattr(mod, 'extract_nouns')
    assert extract_nouns("James works at Microsoft. She lives in Manchester and likes to play the flute.") == ["James", "Microsoft", "Manchester", "flute"]
    score += 2
    print('[PASS] Q2 (+2 marks): extract_nouns')
except Exception as e:
    print('[FAIL] Q2 (0/2 marks): extract_nouns ->', e)

# Test Q3: common_words (3 marks)
try:
    mod = load_mod('Q3')
    common_words = getattr(mod, 'common_words')
    assert common_words("a text and a vocabulary", "a vocabulary") == ["a", "vocabulary"]
    assert common_words(["a", "text", "and", "a", "vocabulary"], ["a", "vocabulary"]) == ["a", "vocabulary"]
    score += 3
    print('[PASS] Q3 (+3 marks): common_words')
except Exception as e:
    print('[FAIL] Q3 (0/3 marks): common_words ->', e)

# Test Q4: build_word_vowels (3 marks)
try:
    mod = load_mod('Q4')
    build_word_vowels = getattr(mod, 'build_word_vowels')
    wv = build_word_vowels("Write code to initialize an array and process a list of words".split()); assert "Write" in wv[5][2] and "array" in wv[5][2] and "code" in wv[4][2] and wv[0][0] == set()
    score += 3
    print('[PASS] Q4 (+3 marks): build_word_vowels')
except Exception as e:
    print('[FAIL] Q4 (0/3 marks): build_word_vowels ->', e)

print(f"\n>>> TỔNG ĐIỂM: {score} / 10 <<<")