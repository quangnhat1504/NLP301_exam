"""Chấm điểm tự động cho Đề SU23 PE2 (nlp301-pe2-su-2023-663) (Thang 10 điểm)."""
import importlib.util
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

def load_mod(name):
    path = os.path.join(BASE_DIR, f'{name}.py')
    spec = importlib.util.spec_from_file_location(f'{os.path.basename(BASE_DIR)}_{name}', path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

print(">>> CHẤM ĐỀ: Đề SU23 PE2 (nlp301-pe2-su-2023-663) <<<\n")
score = 0

# Test Q1: percent (2 marks)
try:
    mod = load_mod('Q1')
    percent = getattr(mod, 'percent')
    assert round(percent("the", "the cat and the dog"), 2) == 40.0
    assert percent("nlp", "") == 0.0
    score += 2
    print('[PASS] Q1 (+2 marks): percent')
except Exception as e:
    print('[FAIL] Q1 (0/2 marks): percent ->', e)

# Test Q2: split_punctuation (2 marks)
try:
    mod = load_mod('Q2')
    split_punctuation = getattr(mod, 'split_punctuation')
    assert split_punctuation("Reset your password if you just can't remember your old one.") == ["Reset", "your", "password", "if", "you", "just", "can", "'", "t", "remember", "your", "old", "one", "."]
    score += 2
    print('[PASS] Q2 (+2 marks): split_punctuation')
except Exception as e:
    print('[FAIL] Q2 (0/2 marks): split_punctuation ->', e)

# Test Q3: short_words_freqdist (3 marks)
try:
    mod = load_mod('Q3')
    short_words_freqdist = getattr(mod, 'short_words_freqdist')
    res = short_words_freqdist("He would also attend the opening ceremony for the construction of the U.S. Embassy complex in Cau Giay District, as well as meeting students, teachers and scientists at the Hanoi University of Science and Technology"); assert res[0] == "the" and set(res[:4]) == {"the", "of", "as", "and"} and all(len(w) < 4 for w in res)
    score += 3
    print('[PASS] Q3 (+3 marks): short_words_freqdist')
except Exception as e:
    print('[FAIL] Q3 (0/3 marks): short_words_freqdist ->', e)

# Test Q4: pair_pronouns_objects (3 marks)
try:
    mod = load_mod('Q4')
    pair_pronouns_objects = getattr(mod, 'pair_pronouns_objects')
    assert pair_pronouns_objects(" My sister has a dog and she loves him") == [("My sister", "she"), ("a dog", "him")]
    score += 3
    print('[PASS] Q4 (+3 marks): pair_pronouns_objects')
except Exception as e:
    print('[FAIL] Q4 (0/3 marks): pair_pronouns_objects ->', e)

print(f"\n>>> TỔNG ĐIỂM: {score} / 10 <<<")