"""
NLP301c Practical Exam - Question 4
Student : Dang Quang Nhat
Roll No : DE200497
Folder  : NhatDQ_DE200497_NLP301c

[CHECKLIST PHONG THI]
1. Q4 thuong la: Logic True/False (IPv4, Isogram, Repeated question), 2D array, hoac spaCy/NLTK.
2. Neu dung mang 2 chieu set: [[set() for _ in range(cols)] for _ in range(rows)]
3. Neu dung spaCy: nlp = spacy.load("en_core_web_sm") (KHONG goi spacy download trong code nop).
4. Nho Ctrl+S va chay thu `python Q4.py` truoc khi dong goi nop bai.
"""

import re
from collections import Counter


def solve_q4(text: str):
    """Sua ten ham va kieu tra ve theo dung yeu cau de bai Q4."""
    if not text:
        return False
    # TODO: Viet code giai Q4 tai day
    return True


if __name__ == "__main__":
    sample_input = "Sample input from exam"
    result = solve_q4(sample_input)
    print(result)
