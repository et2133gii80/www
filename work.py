# Напишите скрипт на Python 3 (можно использовать стандартную библиотеку, pandas — по желанию), который:
#
# Читает файл telemetry.csv.
#
# Проверяет каждую строку на аномалии:
#
# напряжение вне диапазона 46.0–50.0 В;
#
# температура мотора выше 80.0 °C;
#
# status_code равен 2 (ошибка).
#
# Выводит в консоль краткий отчет:
#
# общее количество строк;
#
# количество строк с каждой аномалией (отдельно по напряжению, температуре и коду ошибки);
#
# первую строку (timestamp), где встретилась каждая аномалия.
#
# Обрабатывает ошибки: если файл не найден или строка битая (например, пустое поле или текст вместо числа) — скрипт не должен падать, а должен вывести предупреждение и продолжить работу.
import csv

import pandas as pd

def read_csv(filename):
    df = pd.read_csv(filename)
    return df

def analyze_v(df):
    filtered_df_v = df[(df['voltage_v'] < 46) | (df['voltage_v'] > 50)]
    return filtered_df_v

def analyze_t(df):
    filtered_df_t = df[df['motor_temp_c'] >  80]
    return filtered_df_t

def analyze_status_code(df):
    filtered_df_status_code = df[df['rtk_status'] == 2]
    return filtered_df_status_code

def main (filename):
    try:
        df = read_csv(filename)
        filtered_df_v = analyze_v(df)
        filtered_df_t = analyze_t(df)
        filtered_df_status_code = analyze_status_code(df)
        total = len(df)
        return f'''общее количество строк:{total},
                                    аномалии по v: {len(filtered_df_v)} первая: {filtered_df_v.timestamp.iloc[0] if len(filtered_df_v) else "-"} ,
                                    аномалии по t: {len(filtered_df_t)} первая: {filtered_df_t.timestamp.iloc[0] if len(filtered_df_v) else "-"},
                                    аномалии по status_code: {len(filtered_df_status_code)} первая: {filtered_df_status_code.timestamp.iloc[0]},
                                    '''
    except FileNotFoundError:
        print('ФАЙЛ НЕ НАЙДЕН')



if __name__ == '__main__':
    print(main('files/telemetry.csv'))

# df = read_csv('files/telemetry.csv')
# print(analyze_v(df))