# print("Привет Создатель")

# name = str(input("Создатель, как к тебе обращаться?:\t "))
# print("Создатель, тебе так идёт это имя!", name)


# number1 = 10
# number2 = 20
# rezult = number1 + number2
# print(rezult)

# name1 = "Арина"
# name2 = "Алёна"
# rezult = name1 + name2
# print(rezult)                                      \t - 4 отступа      \n - новая строка


# name3 = "Арина"
# age = 14
# temperatura = 36,6
# bokis = False
# uchenik = True
# print(f"Ваше имя: {name3}, \nВаш возраст: {age},\nВаша температура: {temperatura}, \nВы ученик?: {uchenik}, \nВы учитель?: {bokis}")

# ................................................

# a = float(input("Введите пожалуйста первую цифру/число:  "))
# b = float(input("Введите пожалуйста вторую цифру/число:  "))

# oper = str(input(Введите, оператора(+  -  \  *):  ))

# if ( oper == "+")
#     a + b
#     print("Cложение {a} + {b} = {a + b}")
# elif ( oper == "-")
#     a - b
#     print("Вычетанипе:  {a} + {b} = {a - b}")
# elif (oper "*")   
#     a * b 
#     print("Умножение:  {a} * {b} = {a * b}")
# elif (oper "\")   
#     a \ b 
#     print("Деление:  {a} / {b} = {a / b}")    
# else:
#     print("Неправельно значение, попробуйте снова!")

# ................................................................


# ==== 12.12.2026 ====


# def PrinSqure() -> float:
#     a = float(input("Введите значение первой стороны!: "))
#     b = float(input("Введите значение второй стороны!: "))
#     rez = a * b
#     return rez

# print(PrinSqure())


# def CaculatorSqure(a: float, b:float) -> float:
#      rez = a * b
#      return rez

# print(CaculatorSqure(a = 10, b = 10))     =аргумент(10,10)=        (a = 10, b = 10) - явно указ


# def PrintMyName(name:str):
#     name = name.capitalize()
#     print("Привет", name)

# print(PrintMyName("Арина"))


# def CaculatorSqure(a: float, b:float) ->float:
#     rez = a * b
#     return rez

# def PrinSqure():
#     a = float(input("Введите значение первой стороны!: "))
#     b = float(input("Введите значение второй стороны!: "))
#     print("Площадь прямоугольника равна:", a * b)

# PrinSqure()
# print(CaculatorSqure(36.6, 3.14))


# def Recursive():
#     def Greeting(st:str):
#         print(st)
#         if len(st) == 0:  #Граничный случай
#             return
#         else:             #рекурсивный случай       
#             Greeting(st[:-1])
#     Greeting("Academiy Top!")
# Recursive()


# def Main():
#     import random
#     coin = random.randint(0,1)
#     playerChoise = Desaider()
#     IsWin(coin,playerChoise)
# def Desaider() -> bool:
#     playerChoise = input("Орёл или решка?\t").strip().lower()
#     return playerChoise == "орёл"
# def IsWin(coin:int, playerChoise:bool):
#     if coin == playerChoise:
#         print("Вы выйграли!")
#     else:
#         print("Вы проиграли!")
# Main()



# урок 3 продвинутое использование функций: создание игры домовой


# nums = [1,2,3,4,5,6,7,8,9,10]
# print(nums)
# nums_squared = list(map(lambda x : x**2, nums))
# print(nums_squared)

# def square(x):
#     return x**2
# nums = [1,2,3,4,5,6,7,8,9,10]
# print(nums)
# nums_squared = []

# for num in nums:
#     nums_squared.append(square(num))


# global_var = 15

# def first():
#     local_var = 10
#     def second():
#         nonlocal local_var
#         local_var = 1
#         global global_var
#         global_var = 2
#     second()
#     print(local_var0)
# first()
# print(first)


# ................................................................


# ==== 26.12.2026 ====
#функция с множеством аргкментов

# def summator(*nums):
#     rez = 1
#     for num in nums:
#         rez += num
#     return rez
# print(summator(1,2,3,4,5,6,7,8,9,10))


# def intro(**data):        # ** - это словарь
#     print("\nData type of argument: ", type(data))

#     for key, value in data.items():
#         print("{} is {}".format(key,value))

# intro(Firstname="Ilya", Lastname="Pesterev", Age=34, Phone=89287207877)
# intro(Firstname="Азамат", Lastname="Осман", Email="skywo@mail.ru", Country="Russia",Age=33, Phone=8999720788)

# /////////////////////////////////////////////////////////////////
# Игра домовой

import random
import time

TASK_PULL=[
    "Прибрать квартиру",
    "Проверить трубы",
    "Покормить собаку",
    "Напугать жильцов",
]
PLACES_PULL=[101,102,103,104,105]
day = []

#генерация дня!
def generate_day():
    day = []
    place_pull[PLACES_PULL[rendom.randint(0, len(PLACES_PULL) - 1)] for i in range(random.randint(3,7))]
    for place in place_pull:
        day.append({place:TASK_PULL[random.randint(0,len(TASK_PULL)) - 1]})
        return day
#отслежевать длительность времени
def time(func):
    def wrapper(*args, **kwargs):
        start_time = time.time()
        rezult = func(*args, **kwargs)
        end_time = time.time()
        prunt(f"Время выполнения:{end_time - start_time} сек.")
        return rezult
    return wrapper
#логика игры
def print_dey(day):
    for task_and_plase in dey:
        for plase, task in task_and_plase.itemes():
            print(f"Задача:{task}, квартира:{place}")
def start_day():
    global_day
    if len(dey) != 0:
        print("День уже начался!")
        return
    day = generate_day()
def complete_task(place, task)
    global day
    if {int(place): task} in day:
        day.remove({int(place): task})
        print("задача выполнена!")
    else:
        print("ошибка в напи сании задачи или кваритиры!")
        print(f"задач осталось {len(day)}")
@timer
def complete_day():
    global day
    if len(day) == 0:
        print("день не нвчат")
        return
    while len(day) != 0:
        print_dey(day)
        place, task = input("Введите через запятую квартиру и задачу:").split(",")
        complete_task(place, task.strip())
        print("День завершен!")
#словаррь из команд и  методов
methods = {
    "Начать день":start_day,
    "Выполните день": complete_day,
    "Выход": lambda:exit(0)
}
#спросим пользователя, что он хочет сделать?
while True:
    for methods_name in methods.keys():
        print(methods_name)
    chose = input("Выберите действие:")
    if chose not in methods.keys():
        continue
    methods[chose]()


