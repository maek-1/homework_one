'''Задача: пользователь вводит емейл вида: "chipichipi@chapa.com"
Вывести ему скрытый емейл вида "c****i@chapa.com"'''

email = input()
one_part, two_part = email.split("@")
one_part = one_part[0] + '****' + one_part[-1]
print(f"{one_part}@{two_part}")