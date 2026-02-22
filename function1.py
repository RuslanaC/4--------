# Задаие 8
text = input("Введите строку: ")
count = sum(1 for c in text if c.isdigit() and int(c) > 5)
print("Количество цифр, больше 5:", count)
