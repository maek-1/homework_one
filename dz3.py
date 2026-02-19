import math

'''1. Есть цена товара и скидка в процентах.
Посчитать, сколько будет стоить товар со скидкой,
 и вывести исходную цену, размер скидки и финальную цену.'''

print("\n Упражнение 1")
price = 60
sale = 10
total_price = price * ((100 - sale) / 100)
total_sale = price - total_price
print(f"Исходная цена: {price}")
print(f"Финальная цена: {total_price}")
print(f"Размер скидки: {total_sale}")

'''2. Известно расстояние между двумя городами в километрах и средняя скорость движения автомобиля. 
Посчитать, за сколько часов можно доехать из одного города в другой.
Вывести расстояние, скорость и время в пути.'''

print("\n Упражнение 2")
distance = 15
average_speed = 100
time = distance / average_speed
print(f"Расстояние: {distance}; Скорость: {average_speed}; Время в пути: {time}.")

'''3. Есть переменная с количеством байт.
Перевести это число в килобайты, мегабайты и гигабайты. 
Всё вывести в консоль с пояснениями.'''

print("\n Упражнение 3")
bits = 1024
kilo_bits = bits / 1024
mega_bits = kilo_bits / 1024
giga_bits = mega_bits / 1024
print(f"байты: {bits}")
print(f"Килобайты: {kilo_bits}")
print(f"Мегабайты: {mega_bits}")
print(f"Гигабайт: {giga_bits}")

'''4. Даны три стороны треугольника. 
Найти его периметр и площадь (по формуле Герона). Вывести всё в консоль.'''

print("\n Упражнение 4")
a,b,c = 3,4,5
perimeter = a + b + c
poly_perimeter = perimeter / 2
square = math.sqrt(poly_perimeter * (poly_perimeter - a) * (poly_perimeter - b) * (poly_perimeter - c))
print(f"Периметр: {perimeter}; Площадь: {square}")

'''5. В переменной лежит количество шагов, пройденных за день, и длина одного шага в метрах.
Посчитать общее расстояние в километрах. Вывести всё в консоль.'''

print("\n Упражнение 5")
amount = 10500
len_step = 1.5
final_distanse = (amount * len_step) / 1000
print(f"Общее расстояние: {final_distanse}")

'''6. Известны масса тела и рост человека, посчитать индекс массы тела
(ИМТ = масса / рост², масса в кг, рост в метрах). Вывести всё красиво '''

print("\n Упражнение 6")
weight = 65
height = 170
IMT = 65 / (height * height)
print(f"ИМТ: {IMT}")

'''3 задание фото'''

print("\n Упражнение 3(фото)")
string = "hhhasdahdfxhHsdh"
one_h = string.find("h")
last_h = string.rfind("h")
print(f"Финальная трока: {string[:one_h+1]}{string[one_h+1:last_h].replace('h', 'H')}{string[last_h:]}")

'''4 задание фото'''

print("\n Упражнение 4(фото)")
lst = [6, 1, 7, 2]
print(f"Отсортировать: {sorted(lst)}")
print(f"количество 1: {lst.count(1)}")
lst.append(42)
print(f"Добавить 42: {lst}")
print(f"Развернуть список: {lst[len(lst)::-1]}")
lst.insert(2, 88)
print(f"Вставить 88: {lst}")
lst.remove(42)
print(f"Удалить 42: {lst}")
print(f"Вывести с 3 до конца: {lst[3::3]}")

'''5 задание фото'''
print("\n Упражнение 5(фото)")
str = "jskefalsdf"
print(f"Третий символ: {str[2]}")
print(f"Предпоследний символ: {str[-2]}")
print(f"Первые 5: {str[:5]}")
print(f"Все до последний двух символо: {str[:-2]}")
print(f"Четные с 0: {str[::2]}")
print(f"Нечетные с 0: {str[::3]}")
print(f"Все символы в обратном порядке: {str[::-1]}")
print(f"Все символы в обратном порядке через один: {str[::-2]}")
print(f"Длина строки: {len(str)}")