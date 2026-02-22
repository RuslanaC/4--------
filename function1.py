# Задаие 6
import re
text = input("Введите строку: ")
numbers = re.findall(r'-?\d+', text) # Находим все числа в строке (целые и отрицательные)
numbers = [int(num) for num in numbers] # Преобразуем в целые числа
count = sum(1 for num in numbers if num < 5)
print("Количество чисел меньше 5:", count)