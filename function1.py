# Задаие 5
import re
text = input("Введите строку: ")

pattern = r'\b(0?[1-9]|[12][0-9]|3[01])\s+' \
          r'(января|февраля|марта|апреля|мая|июня|' \
          r'июля|августа|сентября|октября|ноября|декабря)\s+' \
          r'\d{4}\b'

dates = re.findall(pattern, text, flags=re.IGNORECASE)
if dates:
    print("Найденные даты:")
    for date in dates:
        print(" ".join(date))
else:
    print("Даты не найдены.")
