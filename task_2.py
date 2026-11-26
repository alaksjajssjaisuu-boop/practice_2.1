# Задача 2: Фильтрация данных
# Читает students.txt, считает средний балл, пишет в result.txt
# студентов со средним баллом выше 4.0 и выводит лучшего студента

import os

INPUT_FILE = "students.txt"
OUTPUT_FILE = "result.txt"

def main():
    # Если файла нет — создаем его с примерными данными,
    # чтобы программу можно было запустить сразу
    sample = [
        "Иванов Иван:5,4,3,5",
        "Петров Петр:4,3,4,4",
        "Сидорова Мария:5,5,5,5",
        "Смирнов Олег:3,4,3,4",
        "Кузнецова Анна:5,4,5,4",
    ]
    if not os.path.exists(INPUT_FILE):
        with open(INPUT_FILE, "w", encoding="utf-8") as f:
            f.write("\n".join(sample))
        print(f"Файл {INPUT_FILE} не найден — создан с примерными данными.\n")

    # 1. Читаем файл
    students = {}
    try:
        with open(INPUT_FILE, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                try:
                    name, marks_str = line.split(":")
                    marks = [int(m.strip()) for m in marks_str.split(",") if m.strip()]
                except ValueError:
                    print(f"Пропущена некорректная строка: {line}")
                    continue
                if marks:
                    students[name.strip()] = marks
    except FileNotFoundError:
        print(f"Ошибка: файл {INPUT_FILE} не найден.")
        return

    if not students:
        print("В файле нет корректных данных о студентах.")
        return

    # 2. Считаем средний балл каждого студента
    averages = {name: sum(marks) / len(marks) for name, marks in students.items()}

    # 3. Записываем в result.txt студентов со средним баллом выше 4.0
    good_students = {name: avg for name, avg in averages.items() if avg > 4.0}

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        if good_students:
            for name, avg in good_students.items():
                f.write(f"{name}:{avg:.2f}\n")
            print(f"В файл {OUTPUT_FILE} записано студентов: {len(good_students)}")
        else:
            f.write("Нет студентов со средним баллом выше 4.0\n")
            print("Ни у кого средний балл не выше 4.0")

    # 4. Выводим студента с наивысшим средним баллом
    best_name = max(averages, key=averages.get)
    print(f"Лучший студент: {best_name} — средний балл {averages[best_name]:.2f}")

if __name__ == "__main__":
    main()
