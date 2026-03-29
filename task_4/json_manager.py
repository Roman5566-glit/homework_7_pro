import json
import os
from typing import List, Dict


def init_json_file(filename: str) -> None:
    """Создает начальный JSON-файл, если он отсутствует"""
    initial_data: List[Dict] = [
        {"назва": "Книга 1", "автор": "Автор 1", "рік": 2015, "наявність": True},
        {"назва": "Книга 2", "автор": "Автор 2", "рік": 2018, "наявність": False}
    ]
    if not os.path.exists(filename):
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(initial_data, f, ensure_ascii=False, indent=4)
        print(f"Файл {filename} создан.")


def show_available_books(filename: str) -> None:
    """Загружает JSON и выводит только те книги, которые есть в наличии"""
    with open(filename, 'r', encoding='utf-8') as f:
        books: List[Dict] = json.load(f)

    print("\n--- Список доступных книг ---")
    available = [b for b in books if b["наявність"]]

    if not available:
        print("Доступных книг нет.")
    else:
        for book in available:
            print(f"«{book['назва']}» — {book['автор']} ({book['рік']})")


def add_new_book(filename: str, title: str, author: str, year: int, available: bool) -> None:
    """Считывает данные, добавляет новую книгу и сохраняет обратно"""
    with open(filename, 'r', encoding='utf-8') as f:
        books: List[Dict] = json.load(f)

    new_book = {
        "назва": title,
        "автор": author,
        "рік": year,
        "наявність": available
    }

    books.append(new_book)
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(books, f, ensure_ascii=False, indent=4)

    print(f"\nКнига «{title}» успешно добавлена в базу.")


def main() -> None:
    """Демонстрация работы с JSON"""
    db_file: str = "books.json"

    init_json_file(db_file)

    show_available_books(db_file)

    add_new_book(db_file, "Чистый код", "Роберт Мартин", 2008, True)

    show_available_books(db_file)


if __name__ == "__main__":
    main()
