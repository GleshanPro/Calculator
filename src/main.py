from src.calculate import calculate
from src.calc_error import CalcError

# python -m src.main

def main() -> None:
    """
    Точка входа.
    Осуществляет ввод выражения, выводит результат или ошибку.
    :return: Данная функция ничего не возвращает
    """

    while True:
        try:
            expression = input("Введите выражение (или 'quit' для выхода): ")
            if expression.lower() == 'quit':
                break

            result = calculate(expression)
            print(f"Результат: {result}")
        except OverflowError:
            print("Ошибка: Результат не поместился в памяти")
        except CalcError as e:
            print(f"Ошибка: {e}")
        except IndexError:
            print("Ошибка: Вы не закрыли скобочное выражение")
        except Exception as e:
            print(f"Ошибка: {e}")

        # +-+-+-+-7
        # +-2


        # Вывести ошибки куда-то?

        # PYPATH

if __name__ == "__main__":
    main()
