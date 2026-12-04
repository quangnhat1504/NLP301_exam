"""
NLP301c Practical Exam - Question 3
Student : Dang Quang Nhat
Roll No : DE200497
Folder  : NhatDQ_DE200497_NLP301c

[CHECKLIST PHONG THI]
1. Q3 thuong la: Regex pattern, loc tu/cau (stopwords, prefix, search), hoac NLTK/spaCy.
2. Luu y: re.findall tra ve group (...) neu co capture group -> dung (?:...) neu gom nhom!
3. Giu thu tu + khu trung lap: list(dict.fromkeys(items))
4. Nho Ctrl+S va chay thu `python Q3.py` truoc khi dong goi nop bai.
"""

import re
from collections import Counter


def solve_q3(text: str):
    """Sua ten ham va kieu tra ve theo dung yeu cau de bai Q3."""
    if not text:
        return []
    # TODO: Viet code giai Q3 tai day
    return re.findall(r"\b\w+\b", text)


if __name__ == "__main__":
    sample_input = "Sample input from exam"
    result = solve_q3(sample_input)
    print(result)
