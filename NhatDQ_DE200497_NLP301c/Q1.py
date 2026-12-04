"""
NLP301c Practical Exam - Question 1
Student : Dang Quang Nhat
Roll No : DE200497
Folder  : NhatDQ_DE200497_NLP301c

[CHECKLIST PHONG THI]
1. Doc ky de: Q1 yeu cau viet HAM (return ket qua) hay SCRIPT (print / input())?
2. File phai TU CHUA (self-contained): CHI import thu vien chuan / nltk / spacy.
   TUYET DOI KHONG import file ngoai va KHONG goi nltk.download() trong file nay.
3. Kiem tra edge cases: chuoi rong "", toan khoang trang "   ", dau cau dinh tu, hoa/thuong.
4. Nho Ctrl+S va chay thu `python Q1.py` truoc khi dong goi nop bai.
"""

import re
from collections import Counter


def solve_q1(text: str):
    """Sua ten ham va kieu tra ve theo dung yeu cau de bai Q1."""
    if not text:
        return ""
    # TODO: Viet code giai Q1 tai day
    return re.sub(r"\s+", " ", text).strip()


if __name__ == "__main__":
    sample_input = "Sample input from exam"
    result = solve_q1(sample_input)
    print(result)
