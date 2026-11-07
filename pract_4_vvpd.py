'''Модуль работы с массивом'''
import random as rnd
import numpy as np

def creating_an_array():
    '''Функция создания массива'''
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
                                                    f'под номером '
                                                    f'{i+1} {j+1}: '))
                            break
                        except ValueError:
                            print('Элементы массива - целые числа')
            print('Массив создан')
            break
        elif select_action == '2':
            array = np.zeros((height, wight), dtype=int)
            for i in range(height):
                for j in range(wight):
                    array[i][j] = rnd.randint(0, 100)
            print('Массив создан')
            break
        elif select_action == '3':
            break
        else:
            print('Доступные действия: 1, 2, 3\n')
    return array

def view_array(array):
    '''Функция просмотра массива'''
    print(array)

def sum_of_odd_indexes(array):
    '''Функция суммы элементов с нечетными индексами'''
    s = 0
    for i in range(len(array)):
        for j in range(len(array[i])):
            if (i + 1) % 2 == 1 and (j + 1) % 2 == 1:
                s += array[i][j]
    return s

def sum_of_row_or_column(array):
    '''Функция суммы строки или столбца'''
    while True:
        row_or_column = input('Сумму чего найти:\n'
                              '1. Строка\n'
                              '2. Столбец\n')
        if row_or_column == '1':
            while True:
                try:
                    row_num = int(input('Введите номер строки: '))
                    if row_num <= 0:
                        print('Номер строки - положительное число')
                        continue
                    row = array[row_num - 1]
                    return sum(row)
                except ValueError:
                    print('Номер строки - целое число')
                except IndexError:
                    print('Такой строки в массиве нет')
        elif row_or_column == '2':
            while True:
                try:
                    column_num = int(input('Введите номер столбца: '))
                    if column_num <= 0:
                        print('Номер столбца - положительное число')
                        continue
                    column = array[:, column_num - 1]
                    return sum(column)
                except ValueError:
                    print('Номер столбца - целое число')
                except IndexError:
                    print('Такого стролбца в массиве нет')
        else:
            print('Доступные действи: 1, 2')

def diagonal(array):
    '''Функция вывода диагоналей'''
    if len(array) != len(array[0]):
        print('Матрица должна быть квадратной')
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
    '''Функция поиска строк с 10'''
    rows_with_10 = []
    for i in range(len(array)):
        for j in range(len(array[i])):
            if array[i][j] == 10:
                rows_with_10.append(i+1)
                break
    return rows_with_10

def delete_max_number(array):
    '''Функция удаления столбца с максимальным элементом'''
    del_k = 0
    max_num = array[0][0]
    for i in range(len(array)):
        for j in range(len(array[i])):
            if array[i][j] > max_num:
                max_num = array[i][j]
                del_k = j
    array = np.delete(array, del_k, axis=1)
    print(f'{del_k+1} столбец с числом {max_num} удален')
    return array

def main():
    '''Меню'''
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
                if array.size == 0:
                    print('Массив полностью удален')
                    break
                choise_action_f = input('Введите номер функции:\n'
                                        '1. Сумма элементов '
                                        'с нечетными индексами\n'
                                        '2. Сумма элементов '
                                        'строки или столбца\n'
                                        '3. Вывести главную '
                                        'и побочную диагональ'
                                        '(требуется квадратная '
                                        'матрица)\n'
                                        '4. Поиск строк, где '
                                        'есть хотя бы один '
                                        'элемент = 10\n'
                                        '5. Удаление столбца '
                                        'с максимальным числом\n'
                                        '6. Назад\n')
                if choise_action_f == '1':
                    print(sum_of_odd_indexes(array))
                elif choise_action_f == '2':
                    print(sum_of_row_or_column(array))
                elif choise_action_f == '3':
                    diagonals = diagonal(array)
                    if diagonals is not None:
                        print(f'Главная диагональ: '
                              f'{diagonals[0]}\n'
                              f'Побочная диагональ: '
                              f'{diagonals[1]}\n')
                elif choise_action_f == '4':
                    print(search_10(array))
                elif choise_action_f == '5':
                    array = delete_max_number(array)
                elif choise_action_f == '6':
                    break
                else:
                    print('Доступные действия: '
                          '1, 2, 3, 4, 5, 6')
        elif choise_action == '4':
            break
        else:
            print('Доступные действия: '
                  '1, 2, 3, 4')

main()
