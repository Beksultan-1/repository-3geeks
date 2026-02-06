from datetime import datetime

name = input("Введите имя: ")
now = datetime.now()
# Формат: год:месяц:день - час:минута:секунда
print(f"{now.strftime('%Y:%m:%d - %H:%M:%S')} - Привет, {name}!")