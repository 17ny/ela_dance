'''Модуль работы с массивом'''
import random as rnd
import numpy as np

def read_integer(prompt, invalid_message, *, minimum=None, maximum=None,
                 bounds_message=None):
    '''Читает целое число в заданных границах.'''
    while True:
        try:
            value = int(input(prompt))
        except ValueError:
            print(invalid_message)
            continue
        if (minimum is not None and value < minimum
                or maximum is not None and value > maximum):
            print(bounds_message)
            continue
        return value

def creating_an_array():
    '''Функция создания массива'''
    width = read_integer('Введите ширину массива: ', 'Ширина — целое число.',
                         minimum=1, bounds_message='Ширина должна быть больше нуля.')
    height = read_integer('Введите высоту массива: ', 'Высота — целое число.',
                          minimum=1, bounds_message='Высота должна быть больше нуля.')
    array = None
    while True:
        select_action = input('Выбор варианта создания массива: \n'
                              '1. Вручную \n'
                              '2. Автоматически \n'
                              '3. Выход в главное меню \n')
        if select_action == '1':
            array = np.zeros((height, width), dtype=int)
            for i in range(height):
                for j in range(width):
                    array[i, j] = read_integer(
                        f'Введите элемент под номером {i + 1} {j + 1}: ',
                        'Элементы массива — целые числа.')
            print('Массив создан')
            break
        elif select_action == '2':
            array = np.zeros((height, width), dtype=int)
            for i in range(height):
                for j in range(width):
                    array[i, j] = rnd.randint(0, 100)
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
                              '2. Столбец\n'
                              '3. Назад\n')
        if row_or_column == '1':
            row_count = array.shape[0]
            row_num = read_integer('Введите номер строки: ', 'Номер строки — целое число.',
                                   minimum=1, maximum=row_count,
                                   bounds_message=f'Введите номер строки от 1 до {row_count}.')
            return sum(array[row_num - 1])
        elif row_or_column == '2':
            column_count = array.shape[1]
            column_num = read_integer('Введите номер столбца: ', 'Номер столбца — целое число.',
                                      minimum=1, maximum=column_count,
                                      bounds_message=f'Введите номер столбца от 1 до {column_count}.')
            return sum(array[:, column_num - 1])
        elif row_or_column == '3':
            return None
        else:
            print('Доступные действия: 1, 2, 3')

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
            new_array = creating_an_array()
            if new_array is None:
                print('Создание отменено.')
            else:
                array = new_array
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
                    result = sum_of_row_or_column(array)
                    if result is not None:
                        print(result)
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

if __name__ == '__main__':
    main()
