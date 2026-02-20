from math import gcd

n = int(input("Введите число n: "))

count = 0

for i in range(1, n + 1):
    if i % 2 == 0 and gcd(i, n) != 1:
        count += 1

print("Количество четных чисел, не взаимно простых с", n, "=", count)