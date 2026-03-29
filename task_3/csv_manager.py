import csv
import os
from typing import List


def create_initial_csv(filename: str) -> None:
    """Создает начальный файл с данными, если он еще не существует"""
    data = [
        ["Имя", "Возраст", "Оценка"],
        ["Петро", "21", "90"],
        ["Марина", "22", "85"],
        ["Андрей", "20", "88"]
    ]
    if not os.path.exists(filename):
        with open(filename, mode='w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerows(data)
        print(f"Файл {filename} успешно создан.")


def calculate_average_grade(filename: str) -> float:
    """Читает данные из CSV и вычисляет среднюю оценку"""
    grades: List[int] = []

    with open(filename, mode='r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            grades.append(int(row['Оценка']))

    if not grades:
        return 0.0
    return sum(grades) / len(grades)


def add_student(filename: str, name: str, age: int, grade: int) -> None:
    """Добавляет нового студента в конец CSV-файла"""
    with open(filename, mode='a', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow([name, str(age), str(grade)])
    print(f"Студент {name} успешно добавлен в файл.")


def main() -> None:
    """Демонстрация работы с CSV"""
    db_file: str = "students.csv"

    create_initial_csv(db_file)

    avg_before = calculate_average_grade(db_file)
    print(f"Средняя оценка текущих студентов: {avg_before:.2f}")

    add_student(db_file, "Роман", 16, 100)

    avg_after = calculate_average_grade(db_file)
    print(f"Обновленная средняя оценка: {avg_after:.2f}")


if __name__ == "__main__":
    main()
