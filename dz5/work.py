import math

a = int(input("Введите вес"))
b = float(input("Введите рост"))

IMT = a / math.pow(b, 2)

match IMT:
    case (22,6):
        print("Норма")
    case (16,5):
        print("Дефицит")
    case _:
        print("Другое значениe")
