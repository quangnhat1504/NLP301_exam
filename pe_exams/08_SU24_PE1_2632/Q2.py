r"""
Đề SU24 PE1 (nlp301c-su-2024-pe1-2632) - Q2 (2 marks)

Read content from `input_file` (e.g. upper.txt), convert it to lowercase, and write it to `output_file` (e.g. lower.txt).
"""


def convert_to_lowercase(input_file: str, output_file: str) -> None:
    with open(input_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    lowercase_content = content.lower()
    
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(lowercase_content)


if __name__ == "__main__":
    import os; base = os.path.dirname(__file__); convert_to_lowercase(os.path.join(base, "upper.txt"), os.path.join(base, "lower.txt"))
