# Задаие 11
lines = []
n = int(input("Сколько строк хотите ввести? "))

for i in range(n):
    line = input(f"Введите строку {i+1}: ")
    lines.append(line)

vowels = set("аеёиоуыэюяaeiouAEIOU")
consonants = set("бвгджзйклмнпрстфхцчшщbcdfghjklmnpqrstvwxyzBCDFGHJKLMNPQRSTVWXYZ")

def consonant_vowel_diff(s: str) -> int:
    """
    Вычисляет разницу: количество согласных - количество гласных
    """
    c_count = sum(1 for c in s if c in consonants)
    v_count = sum(1 for c in s if c in vowels)
    return c_count - v_count

lines_sorted = sorted(lines, key=consonant_vowel_diff)# Сортировка по возрастанию разницы

print("\nСтроки, отсортированные по разнице (согласные - гласные):")
for line in lines_sorted:
    diff = consonant_vowel_diff(line)
    print(f"{line} (разница: {diff})")