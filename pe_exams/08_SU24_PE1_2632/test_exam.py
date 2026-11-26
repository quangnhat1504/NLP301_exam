"""Chấm điểm tự động cho Đề SU24 PE1 (nlp301c-su-2024-pe1-2632) (Thang 10 điểm)."""
import importlib.util
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

def load_mod(name):
    path = os.path.join(BASE_DIR, f'{name}.py')
    spec = importlib.util.spec_from_file_location(f'{os.path.basename(BASE_DIR)}_{name}', path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

print(">>> CHẤM ĐỀ: Đề SU24 PE1 (nlp301c-su-2024-pe1-2632) <<<\n")
score = 0

# Test Q1: sentence_to_word_list (2 marks)
try:
    mod = load_mod('Q1')
    sentence_to_word_list = getattr(mod, 'sentence_to_word_list')
    assert sentence_to_word_list("The quick brown fox jumps over the lazy dog") == ["The", "quick", "brown", "fox", "jumps", "over", "the", "lazy", "dog"]
    score += 2
    print('[PASS] Q1 (+2 marks): sentence_to_word_list')
except Exception as e:
    print('[FAIL] Q1 (0/2 marks): sentence_to_word_list ->', e)

# Test Q2: convert_to_lowercase (2 marks)
try:
    mod = load_mod('Q2')
    convert_to_lowercase = getattr(mod, 'convert_to_lowercase')
    import tempfile, os; base = os.path.dirname(__file__); out = os.path.join(tempfile.gettempdir(), "nlp301_lower_test.txt"); convert_to_lowercase(os.path.join(base, "upper.txt"), out); content = open(out, encoding="utf-8").read(); os.remove(out); assert "this is a sample text file." in content and "all letters are uppercase." in content
    score += 2
    print('[PASS] Q2 (+2 marks): convert_to_lowercase')
except Exception as e:
    print('[FAIL] Q2 (0/2 marks): convert_to_lowercase ->', e)

# Test Q3: extract_named_entities (3 marks)
try:
    mod = load_mod('Q3')
    extract_named_entities = getattr(mod, 'extract_named_entities')
    ents = extract_named_entities("Apple Inc. is an American multinational technology company. Its headquarters are in Cupertino, California."); assert any(txt == "Apple Inc." and lbl == "ORG" for txt, lbl in ents) and any(txt == "California" and lbl == "GPE" for txt, lbl in ents)
    score += 3
    print('[PASS] Q3 (+3 marks): extract_named_entities')
except Exception as e:
    print('[FAIL] Q3 (0/3 marks): extract_named_entities ->', e)

# Test Q4: sort_sentence (3 marks)
try:
    mod = load_mod('Q4')
    sort_sentence = getattr(mod, 'sort_sentence')
    assert sort_sentence("the quick brown fox jumps over the lazy dog") == "brown dog fox jumps lazy over quick the the"
    score += 3
    print('[PASS] Q4 (+3 marks): sort_sentence')
except Exception as e:
    print('[FAIL] Q4 (0/3 marks): sort_sentence ->', e)

print(f"\n>>> TỔNG ĐIỂM: {score} / 10 <<<")