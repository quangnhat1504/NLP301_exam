"""
NLP301c Practical Exam - Question 2
Student : Dang Quang Nhat
Roll No : DE200497
Folder  : NhatDQ_DE200497_NLP301c

[CHECKLIST PHONG THI]
1. Doc ky de: Q2 yeu cau viet HAM (return ket qua) hay SCRIPT (print / doc file)?
2. Neu doc/ghi file (vd upper.txt -> lower.txt): dung duong dan tuong doi + encoding="utf-8".
3. File phai TU CHUA (self-contained): KHONG import module tu tao ngoai thu muc nop bai.
4. Nho Ctrl+S va chay thu `python Q2.py` truoc khi dong goi nop bai.
"""

import re
from collections import Counter


def solve_q2(text: str):
    """Sua ten ham va kieu tra ve theo dung yeu cau de bai Q2."""
    if not text:
        return []
    # TODO: Viet code giai Q2 tai day
    return text.split()


if __name__ == "__main__":
    sample_input = "Sample input from exam"
    result = solve_q2(sample_input)
    print(result)
