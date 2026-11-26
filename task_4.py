# Задача 4: Калькулятор с логированием
# Считает, записывает операции в calculator.log,
# показывает последние 5 операций и умеет очищать лог

import os
from datetime import datetime

LOG_FILE = "calculator.log"

def load_log():
    # Возвращает список строк лога (пустой список, если файла нет)
    if os.path.exists(LOG_FILE):
        with open(LOG_FILE, "r", encoding="utf-8") as f:
            return f.read().splitlines()
    return []

def show_last_operations(count=5):
    entries = load_log()
    if not entries:
        print("Лог пуст — операций пока нет.")
        return
    last = entries[-count:]
    print(f"Последние операции ({len(last)}):")
    for line in last:
        print(f"  {line}")

def clear_log():
    with open(LOG_FILE, "w", encoding="utf-8") as f:
        pass
    print("Лог-файл очищен.")

def input_number(prompt):
    # Запрашивает число, повторяет ввод при ошибке
    while True:
        value = input(prompt).strip().replace(",", ".")
        try:
            return float(value)
        except ValueError:
            print("Ошибка: введите число, например 10 или 3.5")

def input_operation():
    while True:
        op = input("Введите операцию (+, -, *, /): ").strip()
        if op in ("+", "-", "*", "/"):
            return op
        print("Ошибка: допустимы только операции +, -, *, /")

def calculate(a, b, op):
    if op == "+":
        return a + b
    if op == "-":
        return a - b
    if op == "*":
        return a * b
    if b == 0:
        raise ZeroDivisionError
    return a / b

def format_number(x):
    # Убирает лишний .0 у целых чисел
    return int(x) if x == int(x) else round(x, 4)

def main():
    print("Калькулятор с логированием.")
    show_last_operations()

    while True:
        a = input_number("\nВведите первое число (или 'exit' для выхода): ")
        op = input_operation()
        b = input_number("Введите второе число: ")

        try:
            result = calculate(a, b, op)
        except ZeroDivisionError:
            print("Ошибка: деление на ноль невозможно.")
            continue

        line = f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] " \
               f"{format_number(a)} {op} {format_number(b)} = {format_number(result)}"
        with open(LOG_FILE, "a", encoding="utf-8") as f:
            f.write(line + "\n")
        print(f"Результат: {format_number(result)} (записано в {LOG_FILE})")

        command = input("Дальше: Enter — новая операция, 'log' — последние 5, "
                        "'clear' — очистить лог, 'exit' — выход: ").strip().lower()
        if command == "exit":
            break
        elif command == "log":
            show_last_operations()
        elif command == "clear":
            clear_log()

if __name__ == "__main__":
    main()
