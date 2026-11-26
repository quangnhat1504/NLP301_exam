"""Chấm điểm tự động cho Đề FA25 PE1 (npl301c-f25-pe1-5691) (Thang 10 điểm)."""
import importlib.util
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

def load_mod(name):
    path = os.path.join(BASE_DIR, f'{name}.py')
    spec = importlib.util.spec_from_file_location(f'{os.path.basename(BASE_DIR)}_{name}', path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

print(">>> CHẤM ĐỀ: Đề FA25 PE1 (npl301c-f25-pe1-5691) <<<\n")
score = 0

# Test Q1: word_frequency (2 marks)
try:
    mod = load_mod('Q1')
    word_frequency = getattr(mod, 'word_frequency')
    assert word_frequency("Cat dog cat Bird DOG bird dog") == {"bird": 2, "cat": 2, "dog": 3}
    score += 2
    print('[PASS] Q1 (+2 marks): word_frequency')
except Exception as e:
    print('[FAIL] Q1 (0/2 marks): word_frequency ->', e)

# Test Q2: extract_long_words (2 marks)
try:
    mod = load_mod('Q2')
    extract_long_words = getattr(mod, 'extract_long_words')
    assert extract_long_words("machine learning is fun and machine learning improves skills") == ["machine", "learning", "improves", "skills"]
    score += 2
    print('[PASS] Q2 (+2 marks): extract_long_words')
except Exception as e:
    print('[FAIL] Q2 (0/2 marks): extract_long_words ->', e)

# Test Q3: extract_alnum_with_digit (3 marks)
try:
    mod = load_mod('Q3')
    extract_alnum_with_digit = getattr(mod, 'extract_alnum_with_digit')
    assert extract_alnum_with_digit("I bought 2apples and 3bananas but item#4 was missing") == ["2apples", "3bananas"]
    score += 3
    print('[PASS] Q3 (+3 marks): extract_alnum_with_digit')
except Exception as e:
    print('[FAIL] Q3 (0/3 marks): extract_alnum_with_digit ->', e)

# Test Q4: is_isogram (3 marks)
try:
    mod = load_mod('Q4')
    is_isogram = getattr(mod, 'is_isogram')
    assert is_isogram("learning") is False
    assert is_isogram("lamp") is True
    assert is_isogram("Six-year-old") is True
    score += 3
    print('[PASS] Q4 (+3 marks): is_isogram')
except Exception as e:
    print('[FAIL] Q4 (0/3 marks): is_isogram ->', e)

print(f"\n>>> TỔNG ĐIỂM: {score} / 10 <<<")