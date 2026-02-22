# Задаие 12
from collections import Counter
lines = []
n = int(input("Сколько строк хотите ввести? "))
for i in range(n):
    line = input(f"Введите строку {i+1}: ")
    lines.append(line)

# Собираем все символы из строк, чтобы посчитать частоту в "алфавите текста"
all_text = ''.join(lines)
alphabet_counter = Counter(all_text)

def max_char_squared_freq(line: str) -> int:
    """
    Возвращает квадрат частоты самого часто встречающегося символа в строке
    относительно его встречаемости во всём тексте.
    """
    if not line:
        return 0
    line_counter = Counter(line)

    max_char = max(line_counter, key=lambda c: line_counter[c])  # Находим символ с наибольшей частотой в строке
    freq_in_alphabet = alphabet_counter[max_char] # Частота этого символа во всём тексте (алфавите)
    return freq_in_alphabet ** 2 # Квадрат частоты

# Сортировка по возрастанию квадрата частоты самого частого символа
lines_sorted = sorted(lines, key=max_char_squared_freq)

print("\nСтроки, отсортированные по критерию квадратичной встречаемости:")
for line in lines_sorted:
    print(line, f"(кв. частота: {max_char_squared_freq(line)})")