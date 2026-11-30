r"""
Đề SP24 PE1 (nlp301c-pe1-sp-2024-1904) - Q1 (2 marks)

Given a list of flower names, return a tuple `(ending_with_lia, longer_than_8)`.
Sample input: ['camellia', 'pendulum', 'petunias', 'begonia', 'dahlia', 'hostas', 'pelorism', 'paperwhite']
Expected: (['camellia', 'dahlia'], ['paperwhite'])
"""


def filter_flowers(flowers: list[str]) -> tuple[list[str], list[str]]:
    ending_with_lia = []
    longer_than_8 = []
    
    for flower in flowers:
        if flower.endswith('lia'):
            ending_with_lia.append(flower)
        if len(flower) > 8:
            longer_than_8.append(flower)
    
    return (ending_with_lia, longer_than_8)


if __name__ == "__main__":
    print(filter_flowers(['camellia', 'pendulum', 'petunias', 'begonia', 'dahlia', 'hostas', 'pelorism', 'paperwhite']))
