import csv
import json
import xml.etree.ElementTree as ET
import os
from typing import List, Dict, Any


class CsvToJsonAdapter:
    """Адаптер для конвертации CSV файла в JSON"""

    @staticmethod
    def convert(csv_filename: str, json_filename: str) -> None:
        if not os.path.exists(csv_filename):
            print(f"Ошибка: Файл {csv_filename} не найден.")
            return

        data: List[Dict[str, str]] = []
        with open(csv_filename, 'r', encoding='utf-8') as csv_file:
            reader = csv.DictReader(csv_file)
            for row in reader:
                data.append(row)

        with open(json_filename, 'w', encoding='utf-8') as json_file:
            json.dump(data, json_file, ensure_ascii=False, indent=4)
        print(f"Успех: {csv_filename} конвертирован в {json_filename}.")


class JsonToCsvAdapter:
    """Адаптер для конвертации JSON файла (список словарей) в CSV"""

    @staticmethod
    def convert(json_filename: str, csv_filename: str) -> None:
        if not os.path.exists(json_filename):
            print(f"Ошибка: Файл {json_filename} не найден.")
            return

        with open(json_filename, 'r', encoding='utf-8') as json_file:
            data: List[Dict[str, Any]] = json.load(json_file)

        if not data:
            print("JSON файл пуст.")
            return

        with open(csv_filename, 'w', newline='', encoding='utf-8') as csv_file:
            writer = csv.DictWriter(csv_file, fieldnames=data[0].keys())
            writer.writeheader()
            writer.writerows(data)
        print(f"Успех: {json_filename} конвертирован в {csv_filename}.")


class XmlToJsonAdapter:
    """Адаптер для конвертации простого XML файла в JSON"""

    @staticmethod
    def convert(xml_filename: str, json_filename: str) -> None:
        if not os.path.exists(xml_filename):
            print(f"Ошибка: Файл {xml_filename} не найден.")
            return

        tree = ET.parse(xml_filename)
        root = tree.getroot()

        data: List[Dict[str, str]] = []
        for element in root:
            item_data = {}
            for sub_element in element:
                item_data[sub_element.tag] = sub_element.text or ""
            data.append(item_data)

        with open(json_filename, 'w', encoding='utf-8') as json_file:
            json.dump(data, json_file, ensure_ascii=False, indent=4)
        print(f"Успех: {xml_filename} конвертирован в {json_filename}.")


def main():
    csv_file = "test_students.csv"
    with open(csv_file, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(["Имя", "Возраст", "Оценка"])
        writer.writerow(["Петро", "21", "90"])
        writer.writerow(["Марина", "22", "85"])

    print("--- Тестирование адаптеров форматов ---")

    CsvToJsonAdapter.convert("test_students.csv", "students_converted.json")

    JsonToCsvAdapter.convert("students_converted.json", "students_back_to.csv")

    xml_file = "test_inventory.xml"
    root = ET.Element("products")
    p1 = ET.SubElement(root, "product")
    ET.SubElement(p1, "name").text = "Молоко"
    ET.SubElement(p1, "price").text = "25"
    tree = ET.ElementTree(root)
    tree.write(xml_file, encoding="utf-8")

    XmlToJsonAdapter.convert("test_inventory.xml", "inventory_converted.json")


if __name__ == "__main__":
    main()
