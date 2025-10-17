import re
from src.calc_error import CalcError


TOKEN_RE = re.compile(r"\s*(\d+(?:\.\d+)?|\*\*|//|[%()+\-*/])")

Token = tuple[str, float | None]  # ("NUM", 12.5) или ("+", None) и т.д.

def tokenize(src: str) -> list:
    '''
    Разбить строку на токены: числа и опера2торы.
    Для числа кладём ("NUM", float_value).
    Для оператора кладём (символ оператора, None).
    В конец добавляем ("EOF", None).
    '''

    if not src or not src.strip() or not src.replace('(', '').replace(')', ''):
        raise CalcError("Пустой ввод")

    pos = 0
    out: list[Token] = []

    nesting_level = 0   # уровень вложенности - для проверки на скобки
    
    while pos < len(src):
        m = TOKEN_RE.match(src, pos)
        if src[pos] == ' ':
            pos += 1
            continue
        elif not m:
            # Покажем "хвост" строки, на котором застряли — это удобно при отладке.
            raise CalcError(f"Некорректный ввод около: '{src[pos:]}'")

        t = m.group(1)
        pos = m.end()

        # Если токен начинается с цифры - это число => сразу превращаем в float
        if t[0].isdigit():
            out.append(("NUM", float(t)))
        else:
            out.append((t, None))
            # подсчёт вложенности и проверка открытости скобочного выражения
            if t[0] == '(':
                nesting_level += 1
            elif t[0] == ')':
                nesting_level -= 1
                if nesting_level < 0:
                    raise CalcError("Вы не открыли скобочное выражение")
                    
            checkSignRow(out, src, pos)
    
    # проверка закрытости скобочного выражения
    if nesting_level > 0:
        raise CalcError("Вы не закрыли скобочное выражение")    

    out.append(("EOF", None))
    return out


# def checkBrackets(symbol):
#     '''
#     Отслеживает количество скобок и проверяет валидность скобочного выражения
#     '''
    
#     match(symbol):
#         case '(':
            

def checkSignRow(out, src, pos):
    '''
    Проверяет, сколько знаков подряд использовано, и в случае нарушения выводит ошибку
    '''
    tokens = [('*', None), ('**', None), ('/', None), ('//', None), ('%', None)] # Могут использоваться лишь 1 раз подряд

    if len(out) > 1 and out[-1] in tokens:
        if out[-2] in tokens:
            raise CalcError(f"Недопустимо использовать знаки '*', '**', '/', '//', '%' подряд: '{src[pos:]}'")
