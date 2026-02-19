'''Задача: пользователь вводит температуру в цельсиях, перевести ее в фаренгейты'''

print("Hello!")
celsius = input("Введите градусы в цельсиях: ")
if celsius.isdigit():
    fahrenheit = 9 / 5 * celsius + 32
    print(f"Фаренгейт: {fahrenheit}")
else:
    print("Неверно введено число")