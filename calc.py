from decimal import Decimal, getcontext
import math

def long_num(num, accuracy): # большое число, числа после запятой
    if accuracy < 0 and num < 0:
        return "Ошибка ввода данных!"
    # Указываем кол-во знаков после запятой
    getcontext().prec = accuracy + 1
    num = Decimal(num)
    return num ** (Decimal(1) / Decimal(2))

def sqrt_symbolic(n): # число, которое преобразуем в вид a√b
    if n < 0:
        return "Ошибка ввода данных!"
    # Нахождения полного корня
    root = math.isqrt(n)
    # Если число - полный квадрат
    if root * root == n:
        return str(root)
    # Ищем наибольший полный квадрат
    for i in range(root, 1, -1):
        if n % (i * i) == 0:
            outside = i
            inside = n // (i * i)
            return f"{outside}√{inside}"
    # Если не нашли квадрат, просто √n
    return f"√{n}"