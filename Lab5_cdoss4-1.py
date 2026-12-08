"""
Program Name: Lab16_cdoss4-1.py
Author: Christian Doss
Purpose: Reads Ohio unemployment rate data from OHUR.csv and creates a time-series line plot
Date: 2026-12-06
"""

import csv
from datetime import datetime
import matplotlib.pyplot as plt

file = 'OHUR.csv'
dates = []
rates = []

with open(file) as f:
    reader = csv.reader(f)
    row_header = next(reader)

    for index, column_header in enumerate(row_header):
        print(f'Column {index}: {column_header}')

    for row in reader:
        try:
            current_date = datetime.strptime(row[0], "%Y-%m-%d")
            rate = float(row[1])
        except ValueError:
            print(f'Skip missing or invalid data for {row}')
        else:
            dates.append(current_date)
            rates.append(rate)