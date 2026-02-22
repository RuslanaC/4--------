# Задаие 7
import string
text = input("Введите строку: ")
text_lower = text.lower()
all_letters = set(string.ascii_lowercase)# Все латинские буквы
used_letters = set(c for c in text_lower if c in all_letters)# Буквы, которые встречаются в строке
unused_letters = sorted(all_letters - used_letters)# Буквы, которых нет в строке
print("Незадействованные латинские буквы:", ''.join(unused_letters))
