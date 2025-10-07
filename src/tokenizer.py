# from src.calc_error import CalcError
# import re

# TOKEN_RE = re.compile(r"\s*(\d+(?:\.\d+)?|\*\*|//|[%()+\-*/])")

# Token = tuple[str, float | None]  # ("NUM", 12.5) или ("+", None) и т.д.

# def tokenize(src: str) -> list:
#     '''
#     Разбить строку на токены: числа и операторы.
#     Для числа кладём ("NUM", float_value).
#     Для оператора кладём (символ, None).
#     В конец добавляем ("EOF", None).
#     '''

#     if not src or not src.strip():
#         raise CalcError("Пустой ввод")

#     pos = 0
#     out: list[Token] = []

#     while pos < len(src):
#         m = TOKEN_RE.match(src, pos)
#         if not m:
#             # Покажем "хвост" строки, на котором застряли — это удобно при отладке.
#             raise CalcError(f"Некорректный ввод около: '{src[pos:]}'")

#         t = m.group(1)
#         pos = m.end()

#         # Если токен начинается с цифры - это число => сразу превращаем в float
#         if t[0].isdigit():
#             out.append(("NUM", float(t)))
#         else:
#             out.append((t, None))


#     out.append(("EOF", None))
#     return out
