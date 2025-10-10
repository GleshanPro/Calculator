import re
from src.calc_error import CalcError


TOKEN_RE = re.compile(r"\s*(\d+(?:\.\d+)?|\*\*|//|[%()+\-*/])")

Token = tuple[str, float | None]  # ("NUM", 12.5) или ("+", None) и т.д.

def tokenize(src: str) -> list:
    '''
    Разбить строку на токены: числа и операторы.
    Для числа кладём ("NUM", float_value).
    Для оператора кладём (символ оператора, None).
    В конец добавляем ("EOF", None).
    '''

    if not src or not src.strip() or not src.replace('(', '').replace(')', ''):
        raise CalcError("Пустой ввод")

    pos = 0
    out: list[Token] = []

    while pos < len(src):
        m = TOKEN_RE.match(src, pos)
        if not m:
            # Покажем "хвост" строки, на котором застряли — это удобно при отладке.
            raise CalcError(f"Некорректный ввод около: '{src[pos:]}'")

        t = m.group(1)
        pos = m.end()

        # Если токен начинается с цифры - это число => сразу превращаем в float
        if t[0].isdigit():
            out.append(("NUM", float(t)))
        else:
            out.append((t, None))
            checkSignRow(out, src, pos)



    out.append(("EOF", None))
    return out


def checkSignRow(out, src, pos):
    '''
    Проверяет, сколько знаков подряд использовано, и в случае нарушения выводит ошибку
    '''
    tokens1 = [('*', None), ('**', None), ('/', None), ('//', None), ('%', None)] # Могут использоваться лишь 1 раз подряд
    minusToken = ('-', None)

    if len(out) > 2 and out[-1] == minusToken:
        if out[-1] == out[-2] == out[-3]:
            raise CalcError(f"Недопустимо использовать более 2 знаков '-' подряд: '{src[pos:]}'")
    elif len(out) > 1 and out[-1] in tokens1:
        if out[-1] == out[-2]:
            raise CalcError(f"Недопустимо использовать знаки '*', '**', '/', '//', '%' подряд: '{src[pos:]}'")
