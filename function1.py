# Задаие 9
# Чтение списка строк
lines = []
n = int(input("Сколько строк хотите ввести? "))

for i in range(n):
    line = input(f"Введите строку {i+1}: ")
    lines.append(line)

# Сортировка по длине строки
lines_sorted = sorted(lines, key=len)

print("\nСтроки, отсортированные по длине:")
for line in lines_sorted:
    print(line)