from src.tokenizer import tokenize

def main() -> None:
    """
    Обязательнная составляющая программ, которые сдаются. Является точкой входа в приложение
    :return: Данная функция ничего не возвращает
    """

    while True:
        try:
            expression = input("Введите выражение (или 'quit' для выхода): ")
            if expression.lower() == 'quit':
                break

            result = tokenize(expression)
            print(f"Результат: {result}")
        except Exception as e:
            print(f"Ошибка: {e}")


if __name__ == "__main__":
    main()
