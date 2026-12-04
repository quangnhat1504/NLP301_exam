"""
NLP301c Practical Exam - Question 3
[QUY DINH PHONG THI FPTU DA NANG]
- KHONG ghi ten hoac MSSV trong ten file / folder / noi dung (tru khi de yeu cau).
- CHI dung thu vien chuan Python (vd: re, string, math, collections, itertools).
- TUYET DOI KHONG import nltk, spacy, numpy, pandas, scikit-learn hay goi pip!
"""

import re
import string
from collections import Counter


def solve_q3(text: str):
    """Sua ten ham va logic theo dung yeu cau de bai Q3."""
    if not text:
        return []
    # TODO: Viet code giai Q3 tai day
    return re.findall(r"\b\w+\b", text)


if __name__ == "__main__":
    sample_input = "Sample input from exam"
    print(solve_q3(sample_input))
