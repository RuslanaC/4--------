# Задаие 2
def is_palindrome(s: str) -> bool:
    # Оставляем только буквы и цифры, приводим к нижнему регистру
    cleaned = ''.join(c.lower() for c in s if c.isalnum())
    return cleaned == cleaned[::-1]

text = input("Введите строку: ")
if is_palindrome(text):
    print("Строка является палиндромом.")
else:
    print("Строка не является палиндромом.")