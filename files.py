# 1, 2, 4, 6, 8, 10

import pandas as pd
import csv

def graph_u():
    df = pd.read_csv('files/telemetry.csv')
    filtered_df_v = df[(df['voltage_v'] < 45) | (df['voltage_v'] > 51)]
    c = filtered_df_v.to_csv('123', index=False)
    return c

print(graph_u())

