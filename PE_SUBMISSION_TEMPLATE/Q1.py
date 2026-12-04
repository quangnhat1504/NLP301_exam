"""
NLP301c Practical Exam - Question 1
[QUY DINH PHONG THI FPTU DA NANG]
- KHONG ghi ten hoac MSSV trong ten file / folder / noi dung (tru khi de yeu cau).
- CHI dung thu vien chuan Python (vd: re, string, math, collections, itertools).
- TUYET DOI KHONG import nltk, spacy, numpy, pandas, scikit-learn hay goi pip!
"""

import re
import string
from collections import Counter


def solve_q1(text: str):
    """Sua ten ham va logic theo dung yeu cau de bai Q1."""
    if not text:
        return ""
    # TODO: Viet code giai Q1 tai day
    return re.sub(r"\s+", " ", text).strip()


if __name__ == "__main__":
    sample_input = "Sample input from exam"
    print(solve_q1(sample_input))
