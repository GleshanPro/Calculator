from src.calc_error import CalcError

Token = tuple[str, float | None]  # ("NUM", 12.5) или ("+", None) и т.д.

def parse_primary(tokens: list[Token], i: int) -> tuple[float, int]:
    '''
    primary := NUM | (expr)
    Парсим число либо скобочное выражение (рекурсия)
    '''

    if tokens[i][0] == "NUM":
        value = tokens[i][1]
        if value is not None:
            value = float(value)
            return value, i+1
        else:
            return 0, 0
    elif tokens[i][0] in ('(', ')'):
        v, i = parse_expr(tokens, i+1)
        return v, i+1
    else:
        raise CalcError("Ожидалось число либо скобочное выражение")


def parse_unary(tokens: list[Token], i: int) -> tuple[float, int]:
    '''
    unary := (+|-) unary | primary
    По факту:
    unary := (+|-)* primary
    Парсим число со знаком либо число без знака (primary)
    '''

    sign = 1.0
    # Выражение вида +-+-+-... или +++---... - пока видим знак,
    # домножаем на 1 или -1
    while tokens[i][0] in ('+', '-'):
        op = tokens[i][0]
        if op == '-':
            sign *= -1.0
        i += 1
    v, i = parse_primary(tokens, i)

    return sign * v, i

def parse_pow(tokens: list[Token], i: int) -> tuple[float, int]:
    '''
    pow := unary(** pow)?
    Парсим unary, затем выполняем возведение в степень (право-ассоциативно)
    '''

    v, i = parse_unary(tokens, i)

    powers = []
    while tokens[i][0] == '**':
        i += 1
        rhs, i = parse_unary(tokens, i)

        powers.append(rhs)

    if len(powers) > 0:
        power = powers[0]
        for p in powers[1:]:
            power **= p

        if isinstance(power, complex) or (v < 0 and power != int(power)):
            raise CalcError("Нет решений в действительных числах")

        if v == 0 and power < 0:
            raise CalcError("Ноль не может быть возвёден в отрицательную степень")

        v **= power

    return v, i

def parse_mul(tokens: list[Token], i: int) -> tuple[float, int]:
    '''
    mul := pow ((*|/|//|%) pow)*
    Умножаем / делим / делим целочисленно / вычисляем остаток pow по мере чтения
    '''

    v, i = parse_pow(tokens, i)

    while tokens[i][0] in ('*', '/', '//', '%'):
        op = tokens[i][0]
        i += 1
        rhs, i = parse_pow(tokens, i)

        # Обрабатываем возможные ошибки
        if op in ('/', '//', '%'):
            if rhs == 0:
                  raise CalcError("Деление на ноль")

            if op in ('//', '%'):
                if v != int(v) or rhs != int(rhs):
                    raise CalcError("Использование операторов '//' или '%' допустимо только для целых")

        # Считаем результат операции
        match(op):
            case '*':
                v *= rhs
            case '/':
                v /= rhs
            case '//':
                v //= rhs
            case '%':
                v %= rhs

    return v, i



def parse_add(tokens: list[Token], i: int) -> tuple[float, int]:
    '''
    add := mul ((+|-) mul)*
    Складываем/вычитаем mul по мере чтения
    '''

    v, i = parse_mul(tokens, i)

    while tokens[i][0] in ('+', '-'):
        op = tokens[i][0]
        i += 1
        rhs, i = parse_mul(tokens, i)
        v = v + rhs if op == '+' else v - rhs

    return v, i



def parse_expr(tokens: list[Token], i: int) -> tuple[float, int]:
    '''
    expr := add
    Возвращает результат парсинга add
    '''

    v, i = parse_add(tokens, i)

    return v, i
