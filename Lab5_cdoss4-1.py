"""
Program Name: Lab16_cdoss4-1.py
Author: Christian Doss
Purpose: Reads Ohio unemployment rate data from OHUR.csv and creates a time-series line plot
Starter Code: None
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

plt.style.use('seaborn-v0_8')
fig, ax = plt.subplots(figsize = (10, 6))
ax.plot(dates, rates, color = 'red', linewidth = 1.5)

ax.set_title('Ohio Unemployment by Month from 1976 - 2022', fontsize = 20)
ax.set_xlabel('Date', fontsize = 14)
ax.set_ylabel('Unemployment Rate', fontsize = 14)
fig.autofmt_xdate()

plt.savefig('Ohio_unemployment.png', bbox_inches = 'tight')