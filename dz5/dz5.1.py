import math
login = input("Введите логин: ")
password = input("Введите пароль: ")
if (not password.isdigit()
        and not password.isalpha()
        and not password.isalnum()
        and not password.isupper()
        and not password.islower()
        and password != login
        and len(password) >= 7):
    print(f"1 - Существует ли треугольник\n"
          f"2 - Является ли год високосным\n"
          f"3- Проверить ходы коня\n"
          f"4 - Проверить в какой четверти координата\n"
          f"5 - Определить рабочий или выходной день\n"
          f"6 - Перевод римских цифр\n"
          f"7 - Анализ ИМТ\n"
          f"8 - Выход")
    choice = input("Выберите действие: ")
    if choice == '1':
        a = input("Введите сторону a: ")
        b = input("Введите сторону b: ")
        c = input("Введите сторону c: ")
        a_parts = a.split(".")
        b_parts = b.split(".")
        c_parts = c.split(".")
        if a.isdigit() or ((a.count(".") == 1 ) and a_parts[0].isdigit() and a_parts[1].isdigit()) \
                and b.isdigit() or ((b.count(".") == 1 ) and b_parts[0].isdigit() and b_parts[1].isdigit())\
                and c.isdigit() or ((c.count(".") == 1 ) and c_parts[0].isdigit() and c_parts[1].isdigit()):
            a = float(a)
            b = float(b)
            c = float(c)
            if a > 0 and b > 0 and c > 0 and (a + b > c) and (a + c > b) and (b + c > a):
                if a == b == c:
                    print("Треугольник равнобедренный")
                elif (a ** 2) + (b ** 2) > (c ** 2):
                    print("Треугольник остроугольный")
                elif (a ** 2) + (b ** 2) == (c ** 2):
                    print("Треугольник прямоугольный")
                else:
                    print("треугольник тупоугольный")
            else:
                print("Треугольник не существует")
        else:
            print("Введено неверное число")
    elif choice == '2':
        year = input("Введите год: ")
        if year.isdigit():
            year = int(year)
            if (year % 4 == 0) and (year % 100 != 0) or (year % 400 == 0):
                print("Год високосный")
            else:
                print("Год не високосный")
        else:
            print("Неверно введен год")
    elif choice == '3':
        x1 = input("Введите x1: ")
        x2 = input("Введите x2: ")
        y1 = input("Введите y1: ")
        y2 = input("Введите y2: ")
        x1_parts = x1.split(".")
        x2_parts = x2.split(".")
        y1_parts = y1.split(".")
        y2_parts = y2.split(".")
        if x1.isdigit() or ((x1.count(".") == 1) and x1_parts[0].isdigit() and x1_parts[1].isdigit()) \
                and x2.isdigit() or ((x2.count(".") == 1) and x2_parts[0].isdigit() and x2_parts[1].isdigit()) \
                and y1.isdigit() or ((y1.count(".") == 1) and y1_parts[0].isdigit() and y1_parts[1].isdigit())\
                and y2.isdigit() or ((y2.count(".") == 1) and y2_parts[0].isdigit() and y2_parts[1].isdigit()):
            x1 = float(x1)
            x2 = float(x2)
            y1 = float(y1)
            y2 = float(y2)
            difference_x = math.fabs(x2 - x1)
            difference_y = math.fabs(y2 - y1)
            if (difference_x == 1 and difference_y == 2) or (difference_x == 2 and difference_y == 1):
                print("Конь может попасть за один ход")
            elif x1 < 1 or x1 > 8 or y1 < 1 or y1 > 8 or x2 < 1 or x2 > 8 or y2 < 1 or y2 > 8:
                print("Конь вышел за пределы доски")
            else:
                print("Конь не может попасть за один ход")
        else:
            print("Неверно введены координаты")
    elif choice == "4":
        x = input("Введите x: ")
        y = input("Введите y: ")
        x_parts = x.split(".")
        y_parts = y.split(".")
        if x.isdigit() or ((x.count(".") == 1) and x_parts[0].isdigit() and x_parts[1].isdigit()) \
                and y.isdigit() or ((y.count(".") == 1) and y_parts[0].isdigit() and y_parts[1].isdigit()):
            x = float(x)
            y = float(y)
            if x > 0:
                if y > 0:
                    print("Точка в 1 четверти")
                else:
                    print("Точка в 4 четверти")
            elif x < 0:
                if y > 0:
                    print("Точка во 2 четверти")
                else:
                    print("Точка в 3 четверти")
            elif x == 0:
                if y == 0:
                    print("Точка в начале координат")
                else:
                    print("Точка на оси Y")
            else:
                print("Точка на оси X")
        print("Неверно введены координаты")







