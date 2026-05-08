import math
import datetime
import os
def log_action(message):
    with open("resources/calculator.log", "a", encoding="utf-8") as f:
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        f.write(f"[{timestamp}] {message}\n")
def show_last_logs():
    if os.path.exists("resources/calculator.log"):
        with open("resources/calculator.log", "r", encoding="utf-8") as f:
            lines = f.readlines()
            if lines:
                print("\n--- Последние 5 операций из лога ---")
                for line in lines[-5:]:
                    print(line.strip())
            else:
                print("\nЛог-файл пока пуст.")
    else:
        open("resources/calculator.log", "w").close()
        print("\nЛог-файл создан.")
def task_4():
    show_last_logs()
    while True:
        print("\nДоступные операции: +, -, *, /, log, sin, clear (очистить лог), exit (выход)")
        op = input("Выберите операцию: ").lower()
        if op == "exit":
            break
        if op == "clear":
            open("resources/calculator.log", "w").close()
            print("Лог очищен.")
            continue
        try:
            num1 = float(input("Введите число (или первое число): "))
            res = 0
            msg = ""
            if op in ['+', '-', '*', '/']:
                num2 = float(input("Введите второе число: "))
                if op == '+':
                    res = num1 + num2
                elif op == '-':
                    res = num1 - num2
                elif op == '*':
                    res = num1 * num2
                elif op == '/':
                    if num2 == 0: raise ZeroDivisionError("Деление на ноль!")
                    res = num1 / num2
                msg = f"{num1} {op} {num2} = {res}"
            elif op == 'log':
                res = math.log(num1)
                msg = f"log({num1}) = {res}"
            elif op == 'sin':
                res = math.sin(math.radians(num1))
                msg = f"sin({num1}) = {res}"
            else:
                print("Неизвестная операция!")
                continue

            print(f"Результат: {res}")
            log_action(msg)
        except ValueError:
            print("Ошибка: введите корректное число.")
        except Exception as e:
            print(f"Ошибка: {e}")
if __name__ == "__main__":
    task_4()