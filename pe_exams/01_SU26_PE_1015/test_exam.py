"""Chấm điểm tự động cho Đề SU26 PE (nlp301c-su26-pe-1015) (Thang 10 điểm)."""
import importlib.util
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

def load_mod(name):
    path = os.path.join(BASE_DIR, f'{name}.py')
    spec = importlib.util.spec_from_file_location(f'{os.path.basename(BASE_DIR)}_{name}', path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

print(">>> CHẤM ĐỀ: Đề SU26 PE (nlp301c-su26-pe-1015) <<<\n")
score = 0

# Test Q1: normalize_sentence_case (2 marks)
try:
    mod = load_mod('Q1')
    normalize_sentence_case = getattr(mod, 'normalize_sentence_case')
    assert normalize_sentence_case("   nATURAL     LANGUAGE     PROCESSING is FUN.") == "Natural language processing is fun."
    assert normalize_sentence_case("   hello,   world!  ") == "Hello, world!"
    assert normalize_sentence_case("   ") == ""
    score += 2
    print('[PASS] Q1 (+2 marks): normalize_sentence_case')
except Exception as e:
    print('[FAIL] Q1 (0/2 marks): normalize_sentence_case ->', e)

# Test Q2: remove_consecutive_words (2 marks)
try:
    mod = load_mod('Q2')
    remove_consecutive_words = getattr(mod, 'remove_consecutive_words')
    assert remove_consecutive_words("This this is is a simple simple simple test") == "This is a simple test"
    assert remove_consecutive_words("Hello hello world") == "Hello world"
    assert remove_consecutive_words("I love NLP and I love AI") == "I love NLP and I love AI"
    score += 2
    print('[PASS] Q2 (+2 marks): remove_consecutive_words')
except Exception as e:
    print('[FAIL] Q2 (0/2 marks): remove_consecutive_words ->', e)

# Test Q3: word_length_counts (3 marks)
try:
    mod = load_mod('Q3')
    word_length_counts = getattr(mod, 'word_length_counts')
    # Lưu ý: Ảnh đề gốc in nhầm 4: 1 cho từ "easier", thực tế "easier" dài 6 ký tự
    assert word_length_counts("AI makes language processing easier") == {2: 1, 5: 1, 6: 1, 8: 1, 10: 1}
    assert word_length_counts("I see dogs!") == {1: 1, 3: 1, 4: 1}
    score += 3
    print('[PASS] Q3 (+3 marks): word_length_counts')
except Exception as e:
    print('[FAIL] Q3 (0/3 marks): word_length_counts ->', e)

# Test Q4: is_valid_ipv4 (3 marks)
try:
    mod = load_mod('Q4')
    is_valid_ipv4 = getattr(mod, 'is_valid_ipv4')
    assert is_valid_ipv4("192.168.1.25") is True
    assert is_valid_ipv4("250.0.0.1") is True
    assert is_valid_ipv4("256.0.0.1") is False
    assert is_valid_ipv4("192.168.1") is False
    assert is_valid_ipv4("192.168.1.a") is False
    assert is_valid_ipv4("192.168.1.-5") is False
    score += 3
    print('[PASS] Q4 (+3 marks): is_valid_ipv4')
except Exception as e:
    print('[FAIL] Q4 (0/3 marks): is_valid_ipv4 ->', e)

print(f"\n>>> TỔNG ĐIỂM: {score} / 10 <<<")