# Задача 1: Базовый анализ текста
# Создает файл text.txt, записывает в него 5 строк, затем анализирует файл

import os

FILENAME = "text.txt"

def main():
    # 1. Создаем файл и записываем в него 5 строк текста
    lines = [
        "Алиса в стране чудес сидела у реки",
        "Ей было скучно, и сестра читала книгу без картинок",
        "Вдруг мимо пробежал белый кролик с часами",
        "Алиса побежала за ним и провалилась в нору",
        "Так начались её удивительные приключения"
    ]

    with open(FILENAME, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

    print(f"Файл {FILENAME} создан, записано {len(lines)} строк.\n")

    # 2. Читаем файл и выводим статистику
    if not os.path.exists(FILENAME):
        print(f"Ошибка: файл {FILENAME} не найден.")
        return

    with open(FILENAME, "r", encoding="utf-8") as f:
        content = f.read()

    text_lines = content.splitlines()

    # Количество строк
    print(f"Количество строк в файле: {len(text_lines)}")

    # Количество слов
    words = content.split()
    print(f"Количество слов в файле: {len(words)}")

    # Самая длинная строка
    longest = max(text_lines, key=len)
    print(f"Самая длинная строка ({len(longest)} символов):")
    print(f"  {longest}")

if __name__ == "__main__":
    main()
