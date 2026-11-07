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
    array = None
    while True:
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

def view_array(array):
    print(array)

def sum_of_odd_indexes(array):
    s = 0
    for i in range(len(array)):
        for j in range(len(array[i])):
            if (i + 1) % 2 == 1 and (j + 1) % 2 == 1:
                s += array[i][j]
    return s

def sum_of_row_or_column(array):

    row_or_column = input('Сумму чего найти:\n'
                          '1. Строка\n'
                          '2. Столбец\n')
    if row_or_column == '1':
        while True:
            try:
                row = array[int(input('Введите номер строки: ')) - 1]
                return sum(row)
            except ValueError:
                print('Номер строки - целое число')
            except IndexError:
                print('Такой строки в матрице нет')
    elif row_or_column == '2':
        while True:
            try:
                column = array[:, int(input('Введите номер столбца: ')) - 1]
                return sum(column)
            except ValueError:
                print('Номер столбца - целое число')
            except IndexError:
                print('Такого стролбца в матрице нет')

def diagonal(array):
    if len(array) != len(array[0]):
        print('Массив должен быть квадратным')
        return None
    else:
        main_diagonal = []
        side_diagonal = []
        len_array = len(array) - 1
        for i in range(len_array + 1):
            main_diagonal.append(int(array[i][i]))
            side_diagonal.append(int(array[i][len_array-i]))
        return main_diagonal, side_diagonal

def search_10(array):
    rows_with_10 = []
    for i in range(len(array)):
        for j in range(len(array[i])):
            if array[i][j] == 10:
                rows_with_10.append(i+1)
                break
    return rows_with_10

def main():
    array = None
    while True:
        choise_action = input('Введите номер действия:\n'
                              '1. Создание массива\n'
                              '2. Просмотр массива\n'
                              '3. Выполнение функций\n'
                              '4. Выход\n')
        if choise_action == '1':
            array = creating_an_array()
            if array is None:
                print('Массив не был создан')
                continue
        elif choise_action == '2':
            if array is None:
                print('Массив еще не был создан')
                continue
            else:
                view_array(array)
        elif choise_action == '3':
            if array is None:
                print('Массив не был создан')
                continue
            while True:
                choise_action_f = input('Введите номер функции:\n'
                                        '1. Сумма элементов с нечетными индексами\n'
                                        '2. Сумма элементов строки или столбца\n'
                                        '3. Вывести главную и побочную диагональ(требуется квадратная матрица)\n'
                                        '4. Поиск строк, где есть хотя бы один элемент = 10\n'
                                        '5. Назад\n')
                if choise_action_f == '1':
                    print(sum_of_odd_indexes(array))
                elif choise_action_f == '2':
                    print(sum_of_row_or_column(array))
                elif choise_action_f == '3':
                    diagonals = diagonal(array)
                    if diagonals is not None:
                        print(f'Главная диагональ: {diagonals[0]}\n'
                              f'Побочная диагональ: {diagonals[1]}\n')
                elif choise_action_f == '4':
                    print(search_10(array))
                elif choise_action_f == '5':
                    break
        elif choise_action == '4':
            break
        else:
            print('Доступные действия: 1, 2, 3, 4')

main()