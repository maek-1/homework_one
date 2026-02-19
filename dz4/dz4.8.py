import math

x = input("Введите x: ")
if x.isdigit():
    x = int(x)
    y = math.cos(x) + math.sin(x)
    print(f"y = {y}")
else:
    print("Неверно введено число")