from src.tokenizer import tokenize
from src.parser import parse_expr

def calculate(src: str) -> float:
    '''
    Объединяет tokenize и parse
    '''
    tokens = tokenize(src)
    parse_result = parse_expr(tokens, 0)
    value = parse_result[0]

    if value % 1 == 0:  # внедрил "красивое" решение
        value = int(value)

    return value
