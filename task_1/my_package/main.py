from math_utils import factorial, gcd
from string_utils import to_upper, trim_spaces


def main() -> None:
    num = 5
    print(f"Факториал {num}: {factorial(num)}")

    a, b = 48, 18
    print(f"НОД чисел {a} и {b}: {gcd(a, b)}")

    raw_text = "   привет, коденавт!   "
    print(f"\nОригинал: '{raw_text}'")

    trimmed = trim_spaces(raw_text)
    print(f"Без пробелов: '{trimmed}'")
    print(f"Верхний регистр: '{to_upper(trimmed)}'")


if __name__ == "__main__":
    main()
