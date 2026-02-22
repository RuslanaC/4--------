# Задаие 10
# Чтение списка строк
lines = []
n = int(input("Сколько строк хотите ввести? "))

for i in range(n):
    line = input(f"Введите строку {i+1}: ")
    lines.append(line)

# Сортировка по количеству слов в строке
lines_sorted = sorted(lines, key=lambda s: len(s.split()))

print("\nСтроки, отсортированные по количеству слов:")
for line in lines_sorted:
    print(line)
