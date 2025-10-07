# from src.calc_error import CalcError # ???????

# Token = tuple[str, float | None]  # ("NUM", 12.5) или ("+", None) и т.д.

# def parse_factor(tokens: list[Token], i: int) -> tuple[float, int]:
#     '''
#     factor := ['+'|'-'] NUM
#     Разрешаем унарный знак, затем ожидаем число ("NUM", float_value).
#     '''
#     sign = 1.0
#     if tokens[i][0] in ('+', '-'):
#         sign = 1.0 if tokens[i][0] == '+' else -1.0
#         i += 1

#     if tokens[i][0] != "NUM":
#         raise CalcError("Ожидалось число")

#     value: float = tokens[i][1]  # tokens[i] == ("NUM", float_value)
#     # value = float(tokens[i][1])  #
#     return sign * value, i + 1


# def parse_term(tokens: list[Token], i: int) -> tuple[float, int]:
#     '''
#     term := factor (('*'|'/') factor)*
#     Выполняем умножения/деления по мере чтения (лево-ассоциативно).
#     '''
#     v, i = parse_factor(tokens, i)

#     while tokens[i][0] in ('*', '/'):
#         op = tokens[i][0]
#         i += 1
#         rhs, i = parse_factor(tokens, i)

#         if op == '/':
#             if rhs == 0:
#                 raise CalcError("Деление на ноль")
#             v = v / rhs
#         else:
#             v = v * rhs

#     return v, i


# def parse_expr(tokens: list[Token], i: int) -> tuple[float, int]:
#     '''
#     expr := term (('+'|'-') term)*
#     Складываем/вычитаем термы по мере чтения.
#     '''
#     v, i = parse_term(tokens, i)

#     while tokens[i][0] in ('+', '-'):
#         op = tokens[i][0]
#         i += 1
#         rhs, i = parse_term(tokens, i)
#         v = v + rhs if op == '+' else v - rhs

#     return v, i
