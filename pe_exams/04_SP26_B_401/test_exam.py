"""Chấm điểm tự động cho Đề SP26 Bộ B (nlp301c-sp26-no1-pe-re-401) (Thang 10 điểm)."""
import importlib.util
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

def load_mod(name):
    path = os.path.join(BASE_DIR, f'{name}.py')
    spec = importlib.util.spec_from_file_location(f'{os.path.basename(BASE_DIR)}_{name}', path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

print(">>> CHẤM ĐỀ: Đề SP26 Bộ B (nlp301c-sp26-no1-pe-re-401) <<<\n")
score = 0

# Test Q1: clean_system_log (2 marks)
try:
    mod = load_mod('Q1')
    clean_system_log = getattr(mod, 'clean_system_log')
    assert clean_system_log("Error404 occurred at 10:45 on server123") == "Error occurred at : on server"
    score += 2
    print('[PASS] Q1 (+2 marks): clean_system_log')
except Exception as e:
    print('[FAIL] Q1 (0/2 marks): clean_system_log ->', e)

# Test Q2: count_unique_bigrams (2 marks)
try:
    mod = load_mod('Q2')
    count_unique_bigrams = getattr(mod, 'count_unique_bigrams')
    assert count_unique_bigrams("smart phone with smart features and smart design") == 7
    assert count_unique_bigrams("a b a b") == 2
    score += 2
    print('[PASS] Q2 (+2 marks): count_unique_bigrams')
except Exception as e:
    print('[FAIL] Q2 (0/2 marks): count_unique_bigrams ->', e)

# Test Q3: extract_forum_tags (3 marks)
try:
    mod = load_mod('Q3')
    extract_forum_tags = getattr(mod, 'extract_forum_tags')
    assert extract_forum_tags("Discussing $AI and $MachineLearning in $2025 trends and $DataScience!") == ["$AI", "$MachineLearning", "$DataScience"]
    assert extract_forum_tags("$usd123 $100") == []
    score += 3
    print('[PASS] Q3 (+3 marks): extract_forum_tags')
except Exception as e:
    print('[FAIL] Q3 (0/3 marks): extract_forum_tags ->', e)

# Test Q4: are_identical_word_usage (3 marks)
try:
    mod = load_mod('Q4')
    are_identical_word_usage = getattr(mod, 'are_identical_word_usage')
    assert are_identical_word_usage("AI will change the world", "the world will change AI") is True
    assert are_identical_word_usage("AI is powerful", "AI is very powerful") is False
    score += 3
    print('[PASS] Q4 (+3 marks): are_identical_word_usage')
except Exception as e:
    print('[FAIL] Q4 (0/3 marks): are_identical_word_usage ->', e)

print(f"\n>>> TỔNG ĐIỂM: {score} / 10 <<<")