# Задаие 17
arr = list(map(int, input("Введите массив через пробел: ").split()))
a = int(input("Введите начало отрезка (a): "))
b = int(input("Введите конец отрезка (b): "))
elements_in_range = [x for x in arr if a <= x <= b]  # Находим элементы, которые принадлежат отрезку [a, b]
print("Элементы, принадлежащие отрезку:", elements_in_range)