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

with open(file) as f:
    reader = csv.reader(f)
    row_header = next(reader)

    for index, column_header in enumerate(row_header):
        print(f'Column {index}: {column_header}')