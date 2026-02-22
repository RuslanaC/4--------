# Задаие 19
arr = list(map(int, input("Введите список чисел через пробел: ").split()))
count = 0
n = len(arr)
# Проверяем каждый элемент, можно ли его представить как сумму двух других
for i in range(n):
    found = False
    for j in range(n):
        for k in range(j + 1, n):
            if i != j and i != k and arr[i] == arr[j] + arr[k]:
                found = True
                break
        if found:
            break
    if found:
        count += 1
print("Количество элементов, которые можно получить как сумму двух других:", count)