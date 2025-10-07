import re

TOKEN_RE = re.compile(r"\s*(\d+(?:\.\d+)?|[+\-*/])")

class CalcError(Exception):
    '''Понятные ошибки калькулятора.'''
    pass

Token = tuple[str, float | None]  # ("NUM", 12.5) или ("+", None) и т.д.

def tokenize(src: str) -> list:
    '''
    Разбить строку на токены: числа и операторы.
    Для числа кладём ("NUM", float_value).
    Для оператора кладём (символ, None).
    В конец добавляем ("EOF", None).
    '''
    
    if not src or not src.strip():
        raise CalcError("Пустой ввод")
    
    return 0
    
    
# def tokenize(text):
#     TOKEN_RE_EXT = re.compile(r"""
#         \s* # пропускаем пробелы перед каждым токеном
#         (
#             [+-]?\d+(?:\.\d+)?  # число: целое или с точкой, например 12 или 3.14
#             | \*\*   # ** (обязательно раньше *)
#             | //     
#             | [%()+\-*/]   # один из операторов: + - * /
#         )
#     """, re.VERBOSE)
    
#     tokens = [m.group(1) for m in TOKEN_RE_EXT.finditer(text)]
#     print(tokens)
    
#     # for m in TOKEN_RE_EXT.finditer(text):
#     #     print(m.group(1), "at", (m.start(), m.end()))
    
#     # for index, op_match in enumerate(TOKEN_RE.finditer(text)):
#     #     print("# match is {0}, match is {1}".format(index, op_match))
#     #     for group in op_match.groups():
#     #         print("Finded group: ", group)
#     return 0