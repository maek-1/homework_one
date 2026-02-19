speed = input("Введите скорость: ")
location = input("1 - школьная зона; 2 - другое")
if speed.isdigit():
    speed = int(speed)
    if location == '2':
        if speed == 100:
            print("Лишение")
        elif speed >= 80 and speed <= 99:
            print("Базовый штраф")
        elif speed >= 60 and speed < 80:
            print("Предупреждение")
        else:
            print("Допустимая скорость")
    else:
        print("Высокий штраф")
else:
    print("Неправильно введено число")
