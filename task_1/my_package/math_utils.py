def factorial(n: int) -> int:
    """Вычисляет факториал целого числа n"""
    if n < 0:
        raise ValueError("Число должно быть неотрицательным")
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)


def gcd(a: int, b: int) -> int:
    """Находит наибольший общий делитель (НОД) двух чисел"""
    while b:
        a, b = b, a % b
    return a
