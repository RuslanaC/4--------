# Функция 2
def max_d(n: int) -> int:
    """
    Возвращает максимальную цифру числа n, которая не делится на 3.
    Если такой цифры нет, возвращает -1.
    """
    n = abs(n)  # работаем с положительным числом
    max_digit = -1
    
    while n > 0:
        digit = n % 10
        if digit % 3 != 0 and digit > max_digit:
            max_digit = digit
        n //= 10
    
    return max_digit
number = int(input("Введите число: "))

result = max_d(number)

if result == -1:
    print("Цифр, не делящихся на 3, нет.")
else:
    print("Максимальная цифра, не делящаяся на 3:", result)