from src.calculate import calculate
from src.calc_error import CalcError

def main() -> None:
    """
    Точка входа.
    Осуществляет ввод выражения, выводит результат или ошибку.
    :return: Данная функция ничего не возвращает
    """

    while True:
        expression = input("Введите выражение (или 'quit' для выхода): ")
        if expression.lower() == 'quit':
            break

        try:
            result = calculate(expression)
            print(result)
        except IndexError:
            print("Ошибка: Вы не закрыли скобочное выражение")
        except OverflowError:
            print("Ошибка: Результат не поместился в памяти")
        except CalcError as e:
            print(f"Ошибка: {e}")
        except Exception as e:
            print(f"Ошибка: {e}")


            # !! (-1**1)/2 не должно выдавать ошибку


if __name__ == "__main__":
    main()
