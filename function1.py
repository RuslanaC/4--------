# Задаие 14
lines = []
n = int(input("Сколько строк вы хотите ввести? "))
for i in range(n):
    line = input(f"Введите строку {i+1}: ")
    lines.append(line)

def average_mirror_triplets(line: str) -> float:
    """
    Считает среднее количество зеркальных троек в строке.
    Зеркальная тройка: символы [i], [i+1], [i+2], где [i] == [i+2]
    """
    if len(line) < 3:
        return 0.0
    count = 0
    total = len(line) - 2  # всего возможных троек
    for i in range(total):
        if line[i] == line[i + 2]:
            count += 1
    return count / total  # среднее количество

# Сортировка строк по возрастанию среднего количества зеркальных троек
lines_sorted = sorted(lines, key=average_mirror_triplets)

print("\nСтроки, отсортированные по среднему количеству зеркальных троек:")
for line in lines_sorted:
    avg = average_mirror_triplets(line)
    print(f"{line} (среднее зеркальных троек: {avg:.2f})")