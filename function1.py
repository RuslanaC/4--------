# Задаие 18
arr = list(map(int, input("Введите массив через пробел: ").split()))
positives = [x for x in arr if x > 0]  # Разделяем положительные и отрицательные элементы
negatives = [x for x in arr if x < 0]
result = positives + negatives  # Объединяем список
print("Массив с положительными элементами сначала, отрицательными потом:")
print(result)