'''Модуль работы с массивом'''
import colorsys
import os
import random as rnd
import shutil
import sys
import time
from contextlib import contextmanager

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

RESET = '\x1b[0m'
SLOT_MIN_COLUMNS = 34
SLOT_MIN_LINES = 14
REEL_STOP_TIMES = (0.90, 1.40, 1.95)


def rgb_supported():
    if ('ELA_DANCE_PLAIN' in os.environ or not sys.stdin.isatty()
            or not sys.stdout.isatty()):
        return False
    if os.name != 'nt':
        return os.environ.get('TERM') != 'dumb' or os.environ.get('TERM_PROGRAM') == 'vscode'

    import ctypes
    import msvcrt
    from ctypes import wintypes

    console = ctypes.windll.kernel32
    output = wintypes.HANDLE(msvcrt.get_osfhandle(sys.stdout.fileno()))
    mode = wintypes.DWORD()
    return bool(console.GetConsoleMode(output, ctypes.byref(mode))
                and console.SetConsoleMode(output, wintypes.DWORD(mode.value | 0x0004)))


def rgb_frame(rows, cell_width, phase):
    lines = []
    for row_index, row in enumerate(rows):
        cells = []
        for column_index, value in enumerate(row):
            hue = (phase + column_index * 0.09 + row_index * 0.065) % 1
            red, green, blue = (round(channel * 255) for channel in colorsys.hsv_to_rgb(hue, 0.68, 1))
            cells.append(f'\x1b[38;2;{red};{green};{blue}m{value:>{cell_width}}{RESET}')
        lines.append('  '.join(cells))
    return '\n'.join(lines)


@contextmanager
def live_terminal():
    if os.name == 'nt' or not sys.stdin.isatty():
        restore_input = None
    else:
        import termios
        import tty

        fd = sys.stdin.fileno()
        settings = termios.tcgetattr(fd)
        tty.setcbreak(fd)
        restore_input = (termios, fd, settings)

    try:
        sys.stdout.write('\x1b[?1049h\x1b[?25l')
        sys.stdout.flush()
        yield
    finally:
        if restore_input is not None:
            termios, fd, settings = restore_input
            termios.tcsetattr(fd, termios.TCSADRAIN, settings)
        sys.stdout.write(f'{RESET}\x1b[?25h\x1b[?1049l')
        sys.stdout.flush()


def read_view_key(seconds):
    if os.name != 'nt':
        from select import select

        if select([sys.stdin], [], [], seconds)[0]:
            data = os.read(sys.stdin.fileno(), 1)
            return data.decode('ascii', errors='ignore').lower() if data else '\n'
        return ''

    import msvcrt

    deadline = time.monotonic() + seconds
    while time.monotonic() < deadline:
        if msvcrt.kbhit():
            key = msvcrt.getwch()
            if key in ('\x00', '\xe0'):
                msvcrt.getwch()
                continue
            return key.lower()
        time.sleep(0.01)
    return ''


def draw_screen(lines):
    sys.stdout.write('\x1b[H' + '\x1b[K\n'.join(lines) + '\x1b[J')
    sys.stdout.flush()


def slot_prizes(rows):
    '''Возвращает выигрыш по каждой горизонтальной линии.'''
    prizes = {}
    for row_index, (first, second, third) in enumerate(rows):
        if first == second == third:
            prizes[row_index] = 100 if first == 7 else 30
        elif (first, second, third) in ((1, 2, 3), (3, 2, 1)):
            prizes[row_index] = 20
        elif first == second or second == third or first == third:
            prizes[row_index] = 5
    return prizes


def slot_lines(reels, stopped, score, prizes=None, *, use_color=True):
    winning_rows = prizes or {}
    title = f'\x1b[1;38;2;237;168;255mСЛОТЫ{RESET}' if use_color else 'СЛОТЫ'
    lines = [
        f' {title}   Счёт: {score} оч.',
        '     ' + ' '.join('  ●  ' if done else '  ◌  ' for done in stopped),
        '    ╔═════╦═════╦═════╗',
    ]
    for row in range(3):
        if row:
            lines.append('    ╠═════╬═════╬═════╣')
        digits = []
        for column, reel in enumerate(reels):
            if not use_color:
                digits.append(f'  {reel[row]}  ')
                continue
            if row in winning_rows:
                color = '\x1b[1;38;2;255;228;128;48;2;81;54;15m'
            elif stopped[column]:
                color = '\x1b[1;38;2;120;243;207m'
            else:
                color = '\x1b[1;38;2;219;158;255m'
            digits.append(f'{color}  {reel[row]}  {RESET}')
        label = '▶' if row in winning_rows else ' '
        bonus = f' +{winning_rows[row]}' if row in winning_rows else ''
        lines.append(f' {label}{row + 1} ║' + '║'.join(digits) + f'║{bonus}')
    lines.append('    ╚═════╩═════╩═════╝')
    if prizes is None:
        lines.extend(['  Барабаны крутятся…', '  Enter — отменить прокрутку'])
    else:
        total = sum(prizes.values())
        if total:
            headline = f'ДЖЕКПОТ! Вы выиграли {total} оч.' if 100 in prizes.values() else f'Вы выиграли {total} оч.'
            lines.append(f'\x1b[1;38;2;255;217;111m  {headline}{RESET}' if use_color else headline)
        else:
            lines.append('  В этот раз без выигрыша.')
    lines.extend([' 777 +100 | Тройка +30', ' 123/321 +20 | Пара +5'])
    return lines


def animate_reels(result, score):
    '''Прокручивает барабаны и возвращает False при отмене.'''
    reels = [[rnd.randrange(10) for _ in range(3)] for _ in range(3)]
    stopped = [False] * len(REEL_STOP_TIMES)
    next_steps = [0.0] * len(REEL_STOP_TIMES)
    with live_terminal():
        start = time.monotonic()
        while not all(stopped):
            elapsed = time.monotonic() - start
            for column, stop_time in enumerate(REEL_STOP_TIMES):
                if stopped[column]:
                    continue
                if elapsed >= stop_time:
                    reels[column] = result[column]
                    stopped[column] = True
                elif elapsed >= next_steps[column]:
                    reels[column] = [rnd.randrange(10), *reels[column][:2]]
                    next_steps[column] = elapsed + 0.06 + 0.16 * (elapsed / stop_time) ** 3
            if all(stopped):
                break
            draw_screen(slot_lines(reels, stopped, score))
            if read_view_key(0.035) in ('\r', '\n'):
                return False
    return True


def choose_slot_action(first_option):
    while True:
        print(f'1. {first_option}\n2. Выход')
        choice = input('Введите номер действия: ').strip()
        if choice in ('1', '2'):
            return choice
        print('Введите 1 или 2.')


def play_slots(score, *, animate, use_color):
    '''Крутит три барабана до возврата в просмотр матрицы.'''
    while True:
        reels = [[rnd.randrange(10) for _ in range(3)] for _ in range(3)]
        if animate and not animate_reels(reels, score):
            print('Прокрутка отменена.')
            return score
        prizes = slot_prizes(zip(*reels))
        score += sum(prizes.values())
        print('\n'.join(slot_lines(reels, [True] * 3, score, prizes, use_color=use_color)))
        if choose_slot_action('Крутить ещё') == '2':
            return score


def print_matrix_preview(array, *, use_color, columns, height):
    '''Печатает предпросмотр, оставляя матрицу над обычным меню.'''
    print(f'\nПредпросмотр матрицы {array.shape[0]} × {array.shape[1]}')
    if array.size == 0 or not use_color:
        print(array)
        return
    rows = [[str(value) for value in row] for row in array]
    cell_width = max(len(value) for row in rows for value in row)
    matrix_width = (cell_width + 2) * array.shape[1] - 2
    frames = 9 if matrix_width < columns and len(rows) + 1 < height else 1
    phase = time.monotonic() * 0.30
    for frame_index in range(frames):
        if frame_index:
            time.sleep(0.045)
            sys.stdout.write(f'\x1b[{len(rows)}A\r')
        print(rgb_frame(rows, cell_width, phase + frame_index * 0.035), flush=True)


def view_array(array, score=0):
    '''Функция просмотра массива'''
    while True:
        use_color = rgb_supported()
        columns, height = shutil.get_terminal_size()
        print_matrix_preview(array, use_color=use_color, columns=columns, height=height)
        if choose_slot_action('Крутить слоты') == '2':
            return score
        animate = use_color and columns >= SLOT_MIN_COLUMNS and height >= SLOT_MIN_LINES
        score = play_slots(score, animate=animate, use_color=use_color)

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
    slot_score = 0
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
                slot_score = view_array(array, slot_score)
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
