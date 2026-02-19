'''Задача: вводится количество секунд.
Узнать сколько в этих секундах часов, минут, и секунд в остатке'''

amount_sec = input()
if amount_sec.isdigit():
    amount_sec = int(amount_sec)
    hours = amount_sec // 3600
    minut = (amount_sec % 3600) // 60
    sec = amount_sec % 60
    print(f"{hours} часов {minut} минут {sec} секунд")
else:
    print("Неверно введено число")


