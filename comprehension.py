from random import randint
import time
from functools import reduce


def compare(lst):
    if lst > 0:
        return True
    return False


def first_task():
    user_count = input('Введите длину списка: ')
    if user_count.isdigit():
        user_count = int(user_count)
        length_list = [x for x in range(user_count)]
        print(list(map(str, length_list)))


def second_task():
    a = [randint(-100, 100) for _ in range(10)]
    print(f'Изначальный список: {a}')
    print(f'Отфильтрованный список: {list(filter(compare, a))}')


def palindrom(string):
    if string[::] == string[::-1]:
        return True
    return False


def third_task(lst):
    print(list(filter(palindrom, lst)))


def check_time(function):
    def output_function(*args):
        start_time = time.time()

        result = function(*args)

        end_time = time.time()

        print(f'На выполнение функции было затрачено {end_time - start_time} секунд')
        return result

    return output_function


@check_time
def summary_objects(*args):
    summ = sum(args)
    return summ


def get_length(lst):
    return lst.get('length')


def get_width(lst):
    return lst.get('width')


def get_square(lst, lst1):
    return lst * lst1


def fifth_task():
    rooms = [
        {"name": "Kitchen", "length": 6, "width": 4},
        {"name": "Room 1", "length": 5.5, "width": 4.5},
        {"name": "Room 2", "length": 5, "width": 4},
        {"name": "Room 3", "length": 7, "width": 6.3},
    ]

    length_list = list(map(get_length, rooms))
    width_list = list(map(get_width, rooms))

    square_rooms = list(map(get_square, length_list, width_list))
    print(f"Площадь каждой комнаты составляет: {square_rooms}")

    square_flat = reduce(lambda x, y: x + y, square_rooms)
    print(f'Площадь всей квартиры составляет: {square_flat}')


def menu():
    is_continue = True
    print(f'Готовое ДЗ по лямбдам, декораторам, мапам и редусам \nЗадачек было 5. Решено на удивление тоже 5.')
    while is_continue:
        choise_teacher = input("Ввведите номер задачи для проверки(1-5), 0 если захотите проверку закончить: ")
        if choise_teacher == '1':
            first_task()
        elif choise_teacher == '2':
            second_task()
        elif choise_teacher == '3':
            third_task(
                lst=['level', 'apple', 'radar', 'mountain', 'kayak', 'python', 'rotor', 'window', 'river', 'madam'])
        elif choise_teacher == '4':
            print(summary_objects(5, 7, 9))
        elif choise_teacher == '5':
            fifth_task()
        elif choise_teacher == '0':
            is_continue = False
        else:
            print('Что-то пошло не так. Работает только варианты от 0 до 5 включительно')


menu()
