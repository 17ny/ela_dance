import numpy as np
import random as rnd

def creating_an_array():
    while True:
        try:
            wight = int(input('Введите ширину массива: '))
            if wight <= 0:
                print('Ширина - положительное число')
                continue
            break
        except ValueError:
            print('Ширина это число')
    while True:
        try:
            height = int(input('Введите высоту массива: '))
            if height <= 0:
                print('Высота - положительное число')
                continue
            break
        except ValueError:
            print('Высота это число')
    while True:
        array = None
        select_action = input('Выбор варианта создания массива: \n'
                              '1. Вручную \n'
                              '2. Автоматически \n'
                              '3. Выход в главное меню \n')
        if select_action == '1':
            array = np.zeros((height, wight), dtype=int)
            for i in range(height):
                for j in range(wight):
                    while True:
                        try:
                            array[i][j] = int(input(f'Введите элемент '
                                                    f'под номером {i+1} {j+1}: '))
                            break
                        except ValueError:
                            print('Элементы матрицы - целые числа')
            break
        elif select_action == '2':
            array = np.zeros((height, wight), dtype=int)
            for i in range(height):
                for j in range(wight):
                    array[i][j] = rnd.randint(0, 100)
            break
        elif select_action == '3':
            break
        else:
            print('Доступные действия: 1, 2, 3\n')
    return array

def main():
    while True:
        choise_action = input('Введите номер действия:\n'
                             '1. Создание массива\n'
                             '2. Выход\n')
        if choise_action == '1':
            array = creating_an_array()
            if array is None:
                print('Массив не был создан')
                continue
            print(array)
        elif choise_action == '2':
            break

main()