# Функция 3
import math
def smallest_divisor(n: int) -> int:
    """Возвращает наименьший делитель числа n (кроме 1)."""
    n = abs(n)
    if n < 2:
        return n
    for i in range(2, n + 1):
        if n % i == 0:
            return i

def max_not_coprime_not_divisible_by_min_divisor(n: int) -> int:
    """Находит максимальное число < n, которое:
       1) не взаимно просто с n
       2) не делится на наименьший делитель n
    """
    n = abs(n)
    min_div = smallest_divisor(n)

    for k in range(n - 1, 0, -1):
        if math.gcd(n, k) != 1 and k % min_div != 0:
            return k
    return 0

def sum_digits_less_than_5(n: int) -> int:
    """Возвращает сумму цифр числа n, меньших 5."""
    return sum(int(d) for d in str(abs(n)) if int(d) < 5)

number = int(input("Введите число: "))

max_number = max_not_coprime_not_divisible_by_min_divisor(number)
sum_digits = sum_digits_less_than_5(number)

result = max_number * sum_digits

print("Максимальное подходящее число:", max_number)
print("Сумма цифр < 5:", sum_digits)
print("Произведение:", result)