import math
a = input("Введите а: ")
b = input("Введите б: ")
if a.isdigit() and b.isdigit():
    a = int(a)
    b = int(b)
    y = (math.pow(a, 2) / 3) + ((math.pow(a , 2) + 4) / b) + (math.sqrt(math.pow((math.pow(a,2)+4),3))) / 4
    print("y = " , y)
else:
    print("Неправильно введено число")