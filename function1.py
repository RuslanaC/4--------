# Задаие 13
lines = []
n = int(input("Сколько строчек хотите ввести? "))
for i in range(n):
    line = input(f"Введите строку {i+1}: ")
    lines.append(line)

def quadratic_deviation(line: str) -> float:
    """
    Вычисляет квадратичное отклонение между наибольшим ASCII-кодом
    символа и разницей ASCII-кодов зеркально расположенных символов.
    """
    if not line:
        return 0.0

    max_ascii = max(ord(c) for c in line)
    n = len(line)
    deviations = []

    for i in range(n // 2):
        left = ord(line[i])
        right = ord(line[n - 1 - i])
        diff = abs(left - right)
        deviations.append((max_ascii - diff) ** 2)

    # Если длина строки нечётная, можно добавить средний символ (или пропустить)
    if n % 2 == 1:
        mid = ord(line[n // 2])
        deviations.append((max_ascii - mid) ** 2)

    # Среднее квадратичное отклонение
    return sum(deviations) / len(deviations)

# Сортировка строк по возрастанию квадратичного отклонения
lines_sorted = sorted(lines, key=quadratic_deviation)

# Вывод
print("\nСтроки, отсортированные по критерию квадратичного отклонения:")
for line in lines_sorted:
    print(line, f"(квадратичное отклонение: {quadratic_deviation(line):.2f})")