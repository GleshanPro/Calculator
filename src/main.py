from tokenizer import tokenize

def main() -> None:
    """
    Обязательнная составляющая программ, которые сдаются. Является точкой входа в приложение
    :return: Данная функция ничего не возвращает
    """
    
    try:
        # expression = input("Введите выражение (или 'quit' для выхода): ")
        # if expression.lower() == 'quit':
        #     break
        
        #text = "  12 + 3.5 * -2  "
        text: str = "  "
        result = tokenize(text)
        #print(f"Результат: {result}")
    except Exception as e:
        print(f"Ошибка: {e}")
    
    #while True:
        

if __name__ == "__main__":
    main()
