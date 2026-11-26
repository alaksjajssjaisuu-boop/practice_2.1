# Задача 3: CSV-обработка
# Программа для работы с файлом products.csv:
# чтение, добавление товаров, поиск, расчет общей стоимости, сохранение

import csv
import os

FILENAME = "products.csv"
HEADERS = ["Название", "Цена", "Количество"]

def load_products():
    # Читает CSV и возвращает список словарей; при отсутствии файла создает его
    if not os.path.exists(FILENAME):
        initial = [
            {"Название": "Яблоки", "Цена": 100, "Количество": 50},
            {"Название": "Бананы", "Цена": 80, "Количество": 30},
            {"Название": "Молоко", "Цена": 120, "Количество": 20},
            {"Название": "Хлеб", "Цена": 40, "Количество": 100},
        ]
        save_products(initial)
        print(f"Файл {FILENAME} не найден — создан с исходными данными.\n")
        return initial
    products = []
    with open(FILENAME, "r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            products.append({
                "Название": row["Название"],
                "Цена": int(row["Цена"]),
                "Количество": int(row["Количество"]),
            })
    return products

def save_products(products):
    # Сохраняет список товаров обратно в CSV
    with open(FILENAME, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=HEADERS)
        writer.writeheader()
        writer.writerows(products)

def add_product(products):
    name = input("Введите название товара: ").strip()
    if not name:
        print("Ошибка: название не может быть пустым.")
        return
    try:
        price = int(input("Введите цену: "))
        quantity = int(input("Введите количество: "))
    except ValueError:
        print("Ошибка: цена и количество должны быть целыми числами.")
        return
    if price < 0 or quantity < 0:
        print("Ошибка: цена и количество не могут быть отрицательными.")
        return
    # Если товар уже есть — увеличиваем количество
    for p in products:
        if p["Название"].lower() == name.lower():
            p["Количество"] += quantity
            print(f"Товар уже был на складе, количество увеличено до {p['Количество']}.")
            return
    products.append({"Название": name, "Цена": price, "Количество": quantity})
    print(f"Товар '{name}' добавлен.")

def search_product(products):
    query = input("Введите название товара для поиска: ").strip().lower()
    found = [p for p in products if query in p["Название"].lower()]
    if found:
        print("Найдено:")
        for p in found:
            print(f"  {p['Название']}: цена {p['Цена']}, количество {p['Количество']}")
    else:
        print("Товар не найден.")

def total_cost(products):
    total = sum(p["Цена"] * p["Количество"] for p in products)
    print(f"Общая стоимость всех товаров на складе: {total}")

def show_all(products):
    if not products:
        print("Список товаров пуст.")
        return
    print(f"{'Название':<15}{'Цена':>8}{'Количество':>12}")
    for p in products:
        print(f"{p['Название']:<15}{p['Цена']:>8}{p['Количество']:>12}")

def main():
    products = load_products()

    menu = """
--- Меню ---
1 - Показать все товары
2 - Добавить товар
3 - Поиск товара по названию
4 - Общая стоимость склада
5 - Сохранить и выйти
"""
    while True:
        print(menu)
        choice = input("Выберите действие (1-5): ").strip()

        if choice == "1":
            show_all(products)
        elif choice == "2":
            add_product(products)
        elif choice == "3":
            search_product(products)
        elif choice == "4":
            total_cost(products)
        elif choice == "5":
            save_products(products)
            print(f"Данные сохранены в {FILENAME}. До свидания!")
            break
        else:
            print("Ошибка: введите число от 1 до 5.")

if __name__ == "__main__":
    main()
