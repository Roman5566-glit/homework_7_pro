import xml.etree.ElementTree as ET
import os


def init_xml_file(filename: str) -> None:
    """Создает начальный XML-файл с продуктами, если его нет"""
    if not os.path.exists(filename):
        root = ET.Element("products")

        p1 = ET.SubElement(root, "product")
        ET.SubElement(p1, "name").text = "Молоко"
        ET.SubElement(p1, "price").text = "25"
        ET.SubElement(p1, "quantity").text = "50"

        p2 = ET.SubElement(root, "product")
        ET.SubElement(p2, "name").text = "Хлеб"
        ET.SubElement(p2, "price").text = "10"
        ET.SubElement(p2, "quantity").text = "100"

        tree = ET.ElementTree(root)
        tree.write(filename, encoding="utf-8", xml_declaration=True)
        print(f"Файл {filename} успешно создан.")


def display_inventory(filename: str) -> None:
    """Читает XML и выводит названия продуктов и их количество"""
    print("\n--- Состояние склада ---")
    tree = ET.parse(filename)
    root = tree.getroot()

    for product in root.findall('product'):
        name = product.find('name').text
        quantity = product.find('quantity').text
        print(f"Продукт: {name:<10} | Количество: {quantity}")


def update_quantity(filename: str, product_name: str, new_quantity: int) -> None:
    """Находит продукт по имени и обновляет его количество"""
    tree = ET.parse(filename)
    root = tree.getroot()
    found = False

    for product in root.findall('product'):
        name_element = product.find('name')
        if name_element is not None and name_element.text == product_name:
            quantity_element = product.find('quantity')
            if quantity_element is not None:
                quantity_element.text = str(new_quantity)
                found = True
                break

    if found:
        tree.write(filename, encoding="utf-8", xml_declaration=True)
        print(f"\nКоличество товара '{product_name}' обновлено до {new_quantity}.")
    else:
        print(f"\nТовар '{product_name}' не найден.")


def main() -> None:
    """Демонстрация работы с XML"""
    db_file: str = "inventory.xml"

    init_xml_file(db_file)

    display_inventory(db_file)

    update_quantity(db_file, "Молоко", 75)

    display_inventory(db_file)


if __name__ == "__main__":
    main()
