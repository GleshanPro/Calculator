# from src.tokenizer import tokenize
# from src.parser import parse_expr

# def main() -> None:
#     """
#     Обязательнная составляющая программ, которые сдаются. Является точкой входа в приложение
#     :return: Данная функция ничего не возвращает
#     """

#     while True:
#         try:
#             expression = input("Введите выражение (или 'quit' для выхода): ")
#             if expression.lower() == 'quit':
#                 break

#             tokens = tokenize(expression)
#             parse_result = parse_expr(tokens, 0)
#             print(f"Результат: {parse_result}")
#         except Exception as e:
#             print(f"Ошибка: {e}")


# if __name__ == "__main__":
#     main()
