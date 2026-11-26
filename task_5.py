# Задача 5: Система учета книг в библиотеке
# Данные хранятся в library.json, все изменения автоматически сохраняются

import json
import os

DB_FILE = "library.json"
EXPORT_FILE = "available_books.txt"

def load_library():
    # Загружает книги из JSON; если файла нет — создает с примерными данными
    if not os.path.exists(DB_FILE):
        initial = {
            "books": [
                {"id": 1, "title": "Мастер и Маргарита", "author": "Булгаков",
                 "year": 1967, "available": True},
                {"id": 2, "title": "Преступление и наказание", "author": "Достоевский",
                 "year": 1866, "available": False},
            ]
        }
        save_library(initial)
        print(f"Файл {DB_FILE} не найден — создан с примерными данными.\n")
        return initial
    with open(DB_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def save_library(data):
    # Автоматически сохраняет изменения в JSON
    with open(DB_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

def show_all(data):
    books = data["books"]
    if not books:
        print("В библиотеке пока нет книг.")
        return
    print(f"{'ID':<4}{'Название':<30}{'Автор':<20}{'Год':<6}{'Статус'}")
    for b in books:
        status = "доступна" if b["available"] else "взята"
        print(f"{b['id']:<4}{b['title']:<30}{b['author']:<20}{b['year']:<6}{status}")

def search_books(data):
    query = input("Введите автора или название для поиска: ").strip().lower()
    found = [b for b in data["books"]
             if query in b["title"].lower() or query in b["author"].lower()]
    if found:
        print("Найдено:")
        for b in found:
            status = "доступна" if b["available"] else "взята"
            print(f"  [{b['id']}] {b['title']} — {b['author']} ({b['year']}), {status}")
    else:
        print("Ничего не найдено.")

def add_book(data):
    title = input("Введите название книги: ").strip()
    author = input("Введите автора: ").strip()
    if not title or not author:
        print("Ошибка: название и автор не могут быть пустыми.")
        return
    year_str = input("Введите год издания: ").strip()
    if year_str.isdigit():
        year = int(year_str)
    else:
        print("Ошибка: год должен быть числом.")
        return
    new_id = max((b["id"] for b in data["books"]), default=0) + 1
    data["books"].append({
        "id": new_id, "title": title, "author": author,
        "year": year, "available": True
    })
    save_library(data)
    print(f"Книга '{title}' добавлена с ID {new_id}.")

def change_status(data):
    id_str = input("Введите ID книги: ").strip()
    if not id_str.isdigit():
        print("Ошибка: ID должен быть числом.")
        return
    book_id = int(id_str)
    for b in data["books"]:
        if b["id"] == book_id:
            b["available"] = not b["available"]
            status = "возвращена (доступна)" if b["available"] else "взята"
            save_library(data)
            print(f"Книга '{b['title']}' — теперь {status}.")
            return
    print(f"Книга с ID {book_id} не найдена.")

def delete_book(data):
    id_str = input("Введите ID книги для удаления: ").strip()
    if not id_str.isdigit():
        print("Ошибка: ID должен быть числом.")
        return
    book_id = int(id_str)
    for b in data["books"]:
        if b["id"] == book_id:
            data["books"].remove(b)
            save_library(data)
            print(f"Книга '{b['title']}' удалена.")
            return
    print(f"Книга с ID {book_id} не найдена.")

def export_available(data):
    available = [b for b in data["books"] if b["available"]]
    if available:
        with open(EXPORT_FILE, "w", encoding="utf-8") as f:
            f.write("Доступные книги:\n")
            for b in available:
                f.write(f"{b['title']} — {b['author']} ({b['year']})\n")
        print(f"Экспортировано книг: {len(available)}. Файл: {EXPORT_FILE}")
    else:
        with open(EXPORT_FILE, "w", encoding="utf-8") as f:
            f.write("Доступных книг нет\n")
        print("Доступных книг нет, файл создан.")

def main():
    data = load_library()

    menu = """
--- Библиотека ---
1 - Показать все книги
2 - Поиск по автору/названию
3 - Добавить книгу
4 - Изменить статус (взята/возвращена)
5 - Удалить книгу по ID
6 - Экспорт доступных книг в available_books.txt
7 - Выход
"""
    while True:
        print(menu)
        choice = input("Выберите действие (1-7): ").strip()

        if choice == "1":
            show_all(data)
        elif choice == "2":
            search_books(data)
        elif choice == "3":
            add_book(data)
        elif choice == "4":
            change_status(data)
        elif choice == "5":
            delete_book(data)
        elif choice == "6":
            export_available(data)
        elif choice == "7":
            print("Данные сохранены. До свидания!")
            break
        else:
            print("Ошибка: введите число от 1 до 7.")

if __name__ == "__main__":
    main()
