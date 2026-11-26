"""Chấm điểm tự động cho Đề SP24 PE1 (nlp301c-pe1-sp-2024-1904) (Thang 10 điểm)."""
import importlib.util
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

def load_mod(name):
    path = os.path.join(BASE_DIR, f'{name}.py')
    spec = importlib.util.spec_from_file_location(f'{os.path.basename(BASE_DIR)}_{name}', path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

print(">>> CHẤM ĐỀ: Đề SP24 PE1 (nlp301c-pe1-sp-2024-1904) <<<\n")
score = 0

# Test Q1: filter_flowers (2 marks)
try:
    mod = load_mod('Q1')
    filter_flowers = getattr(mod, 'filter_flowers')
    assert filter_flowers(['camellia', 'pendulum', 'petunias', 'begonia', 'dahlia', 'hostas', 'pelorism', 'paperwhite']) == (['camellia', 'dahlia'], ['paperwhite'])
    score += 2
    print('[PASS] Q1 (+2 marks): filter_flowers')
except Exception as e:
    print('[FAIL] Q1 (0/2 marks): filter_flowers ->', e)

# Test Q2: first_three_words (2 marks)
try:
    mod = load_mod('Q2')
    first_three_words = getattr(mod, 'first_three_words')
    assert first_three_words("She received the news of the discovery with equanimity") == ["She", "received", "the"]
    score += 2
    print('[PASS] Q2 (+2 marks): first_three_words')
except Exception as e:
    print('[FAIL] Q2 (0/2 marks): first_three_words ->', e)

# Test Q3: extract_fpt_emails (3 marks)
try:
    mod = load_mod('Q3')
    extract_fpt_emails = getattr(mod, 'extract_fpt_emails')
    assert extract_fpt_emails("Please contact us at contact@fpt.edu.vn for further information. You can also give feedback at feedback@gmail.com") == ["contact@fpt.edu.vn"]
    score += 3
    print('[PASS] Q3 (+3 marks): extract_fpt_emails')
except Exception as e:
    print('[FAIL] Q3 (0/3 marks): extract_fpt_emails ->', e)

# Test Q4: sort_by_frequency (3 marks)
try:
    mod = load_mod('Q4')
    sort_by_frequency = getattr(mod, 'sort_by_frequency')
    assert sort_by_frequency(['table']*10 + ['chair']*9) == ['chair', 'table']
    score += 3
    print('[PASS] Q4 (+3 marks): sort_by_frequency')
except Exception as e:
    print('[FAIL] Q4 (0/3 marks): sort_by_frequency ->', e)

print(f"\n>>> TỔNG ĐIỂM: {score} / 10 <<<")