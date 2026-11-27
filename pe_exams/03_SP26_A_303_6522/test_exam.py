"""Chấm điểm tự động cho Đề SP26 Bộ A (nlp301c-sp26-no1-pe-303 / 6522) (Thang 10 điểm)."""
import importlib.util
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

def load_mod(name):
    path = os.path.join(BASE_DIR, f'{name}.py')
    spec = importlib.util.spec_from_file_location(f'{os.path.basename(BASE_DIR)}_{name}', path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

print(">>> CHẤM ĐỀ: Đề SP26 Bộ A (nlp301c-sp26-no1-pe-303 / 6522) <<<\n")
score = 0

# Test Q1: count_word_frequency (2 marks)
try:
    mod = load_mod('Q1')
    count_word_frequency = getattr(mod, 'count_word_frequency')
    assert count_word_frequency("This phone is great! This phone is fast, and this phone is reliable.") == {"and": 1, "fast": 1, "great": 1, "is": 3, "phone": 3, "reliable": 1, "this": 3}
    score += 2
    print('[PASS] Q1 (+2 marks): count_word_frequency')
except Exception as e:
    print('[FAIL] Q1 (0/2 marks): count_word_frequency ->', e)

# Test Q2: extract_usernames (2 marks)
try:
    mod = load_mod('Q2')
    extract_usernames = getattr(mod, 'extract_usernames')
    assert extract_usernames("Thanks @alice for the update. Please confirm with @bob and @alice tomorrow.") == ["alice", "bob"]
    score += 2
    print('[PASS] Q2 (+2 marks): extract_usernames')
except Exception as e:
    print('[FAIL] Q2 (0/2 marks): extract_usernames ->', e)

# Test Q3: is_spam (3 marks)
try:
    mod = load_mod('Q3')
    is_spam = getattr(mod, 'is_spam')
    assert is_spam("Buy now buy now buy now buy now amazing deal") is True
    assert is_spam("I love learning natural language processing") is False
    assert is_spam("") is False
    score += 3
    print('[PASS] Q3 (+3 marks): is_spam')
except Exception as e:
    print('[FAIL] Q3 (0/3 marks): is_spam ->', e)

# Test Q4: extract_keywords (3 marks)
try:
    mod = load_mod('Q4')
    extract_keywords = getattr(mod, 'extract_keywords')
    assert extract_keywords("AI is transforming the world and creating opportunities in technology") == ["ai", "transforming", "world", "creating", "opportunities", "technology"]
    assert extract_keywords("The students are working on a project in natural language processing") == ["students", "are", "working", "project", "natural", "language", "processing"]
    score += 3
    print('[PASS] Q4 (+3 marks): extract_keywords')
except Exception as e:
    print('[FAIL] Q4 (0/3 marks): extract_keywords ->', e)

print(f"\n>>> TỔNG ĐIỂM: {score} / 10 <<<")