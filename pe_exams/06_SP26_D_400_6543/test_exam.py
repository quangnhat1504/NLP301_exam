"""Chấm điểm tự động cho Đề SP26 Bộ D (nlp301c-sp26-no2-pe-re-400 / 6543) (Thang 10 điểm)."""
import importlib.util
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

def load_mod(name):
    path = os.path.join(BASE_DIR, f'{name}.py')
    spec = importlib.util.spec_from_file_location(f'{os.path.basename(BASE_DIR)}_{name}', path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

print(">>> CHẤM ĐỀ: Đề SP26 Bộ D (nlp301c-sp26-no2-pe-re-400 / 6543) <<<\n")
score = 0

# Test Q1: count_lowercase_words (2 marks)
try:
    mod = load_mod('Q1')
    count_lowercase_words = getattr(mod, 'count_lowercase_words')
    assert count_lowercase_words("This product is amazing and works Perfectly.") == 5
    score += 2
    print('[PASS] Q1 (+2 marks): count_lowercase_words')
except Exception as e:
    print('[FAIL] Q1 (0/2 marks): count_lowercase_words ->', e)

# Test Q2: remove_consecutive_chars (2 marks)
try:
    mod = load_mod('Q2')
    remove_consecutive_chars = getattr(mod, 'remove_consecutive_chars')
    assert remove_consecutive_chars("heyyy!!! I loooove NLP") == "hey! I love NLP"
    score += 2
    print('[PASS] Q2 (+2 marks): remove_consecutive_chars')
except Exception as e:
    print('[FAIL] Q2 (0/2 marks): remove_consecutive_chars ->', e)

# Test Q3: extract_job_titles (3 marks)
try:
    mod = load_mod('Q3')
    extract_job_titles = getattr(mod, 'extract_job_titles')
    assert extract_job_titles("We are hiring Data Scientist and Software Engineer. Join our team as a Junior Developer!") == ["Data Scientist", "Software Engineer", "Junior Developer"]
    score += 3
    print('[PASS] Q3 (+3 marks): extract_job_titles')
except Exception as e:
    print('[FAIL] Q3 (0/3 marks): extract_job_titles ->', e)

# Test Q4: longest_word_per_sentence (3 marks)
try:
    mod = load_mod('Q4')
    longest_word_per_sentence = getattr(mod, 'longest_word_per_sentence')
    assert longest_word_per_sentence("AI is transforming industries. NLP is very powerful!") == ["transforming", "powerful"]
    score += 3
    print('[PASS] Q4 (+3 marks): longest_word_per_sentence')
except Exception as e:
    print('[FAIL] Q4 (0/3 marks): longest_word_per_sentence ->', e)

print(f"\n>>> TỔNG ĐIỂM: {score} / 10 <<<")