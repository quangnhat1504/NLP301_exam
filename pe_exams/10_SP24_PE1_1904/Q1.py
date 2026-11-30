r"""
Đề SP24 PE1 (nlp301c-pe1-sp-2024-1904) - Q1 (2 marks)

Given a list of flower names, return a tuple `(ending_with_lia, longer_than_8)`.
Sample input: ['camellia', 'pendulum', 'petunias', 'begonia', 'dahlia', 'hostas', 'pelorism', 'paperwhite']
Expected: (['camellia', 'dahlia'], ['paperwhite'])
"""


def filter_flowers(flowers: list[str]) -> tuple[list[str], list[str]]:
    if not flowers: 
        return ([],[])
    ending_with_lia = [c for c in flowers if c.endswith("lia")]
    longer_than_8 = [c for c in flowers if len(c) > 8]
    return (ending_with_lia, longer_than_8)


if __name__ == "__main__":
    print(filter_flowers(['camellia', 'pendulum', 'petunias', 'begonia', 'dahlia', 'hostas', 'pelorism', 'paperwhite']))
