"""Chấm điểm tự động cho Đề SP26 Bộ C (nlp301c-sp26-no2-pe-312 / 6397 / 6542) (Thang 10 điểm)."""
import importlib.util
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

def load_mod(name):
    path = os.path.join(BASE_DIR, f'{name}.py')
    spec = importlib.util.spec_from_file_location(f'{os.path.basename(BASE_DIR)}_{name}', path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

print(">>> CHẤM ĐỀ: Đề SP26 Bộ C (nlp301c-sp26-no2-pe-312 / 6397 / 6542) <<<\n")
score = 0

# Test Q1: extract_emails (2 marks)
try:
    mod = load_mod('Q1')
    extract_emails = getattr(mod, 'extract_emails')
    assert extract_emails("Please contact us at support@fpt.com or admin@khoahoc.org for assistance.") == ["support@fpt.com", "admin@khoahoc.org"]
    score += 2
    print('[PASS] Q1 (+2 marks): extract_emails')
except Exception as e:
    print('[FAIL] Q1 (0/2 marks): extract_emails ->', e)

# Test Q2: extract_positive_words (2 marks)
try:
    mod = load_mod('Q2')
    extract_positive_words = getattr(mod, 'extract_positive_words')
    assert extract_positive_words("The movie was amazing and the acting was excellent. Amazing story!") == ["amazing", "excellent"]
    score += 2
    print('[PASS] Q2 (+2 marks): extract_positive_words')
except Exception as e:
    print('[FAIL] Q2 (0/2 marks): extract_positive_words ->', e)

# Test Q3: extract_capitalized_words (3 marks)
try:
    mod = load_mod('Q3')
    extract_capitalized_words = getattr(mod, 'extract_capitalized_words')
    assert extract_capitalized_words("Apple announces new AI System in California") == ["Apple", "System", "California"]
    score += 3
    print('[PASS] Q3 (+3 marks): extract_capitalized_words')
except Exception as e:
    print('[FAIL] Q3 (0/3 marks): extract_capitalized_words ->', e)

# Test Q4: has_repeated_questions (3 marks)
try:
    mod = load_mod('Q4')
    has_repeated_questions = getattr(mod, 'has_repeated_questions')
    assert has_repeated_questions("Where is the library? What time does it open? Where is the library?") is True
    assert has_repeated_questions("How are you? What is your name?") is False
    score += 3
    print('[PASS] Q4 (+3 marks): has_repeated_questions')
except Exception as e:
    print('[FAIL] Q4 (0/3 marks): has_repeated_questions ->', e)

print(f"\n>>> TỔNG ĐIỂM: {score} / 10 <<<")