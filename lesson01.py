# Цель: Написать функцию, которая по значению напряжения и тока выдаёт заключение о состоянии.
# 1. Создайте файл lesson01.py
# 2. Напишите функцию check_power(voltage, current), которая возвращает строку: 'critical' если voltage < 44
# или current > 40; 'warning' если voltage < 47 или current > 30; иначе 'ok'
# 3. Проверьте на значениях: (48.5, 12) → ok, (46.0, 15) → warning, (43.0, 12) → critical, (48.0, 45) → critical
# 4. Напечатайте результаты в виде таблицы

def check_power(voltage, current) -> str:
    if voltage < 44 or current > 40:
        return 'critical'
    elif voltage < 47 or current > 30:
        return 'warning'
    else:
        return 'ok'

cases = {
    48.5 : 12,
    46.0 : 15,
    43.0 : 12,
    48.0 : 45
         }
list_answers = []

for k, v in cases.items():
    answer = check_power(k,v)
    list_answers.append(answer)

#print(list_answers) - проверка



# Цель: Обработать список показаний и найти превышения.
# 1. Дан список: temps = [25.0, 27.5, 92.3, 88.1, 76.4, 95.0, 60.2]
# 2. Посчитайте и напечатайте: количество значений, максимум, минимум, среднее (sum()/len())
# 3. Напечатайте только те значения, что выше 85, с их индексами
# 4. Посчитайте, сколько значений в норме (ниже 85)

def processing (proces_list):
    counts = len(proces_list)
    m_a_x = max(proces_list)
    m_i_n = min(proces_list)
    medium = round(sum(proces_list)/ len(proces_list), 1)

    list_counts = []
    for i in proces_list:
        if i > 85:
            list_counts.append(i)

    list_counts_normal = []
    for i in proces_list:
        if i < 85:
            list_counts_normal.append(i)

    return f'''
        {counts, m_a_x, m_i_n, medium} - 1 часть, 
        {list_counts} - 2 часть, 
        {len(list_counts_normal)} - 3 часть'''

# temps = [25.0, 27.5, 92.3, 88.1, 76.4, 95.0, 60.2]
# print(processing(temps))


# Цель: Извлечь данные из строки лога функциями работы со строками.
# 1. Дана строка: line = '2026-12-06 10:05:12 [ERROR] MOTOR-01: превышение тока'
# 2. Напишите функцию parse_log_line(line), возвращающую словарь с ключами:
# time, level, device, message
# 3. Учтите ловушку: в уровне есть выравнивание пробелами, и split() разобьёт ']'
# отдельным элементом
# 4. Решите через регулярное выражение (модуль re) с именованными группами
# 5. Проверьте на двух-трёх разных строках, включая INFO и DEBUG

# def create_dict(line:str):
#     time = line[0: 19]
#     level = []
#     for i in line:
#         if i == '[' or i == ']':
#             level.append(i)
#     # device
#     # message = line[-1: ]
#
#     return level
# line = '2026-12-06 10:05:12 [ERROR] MOTOR-01: превышение тока'
# print(create_dict(line))