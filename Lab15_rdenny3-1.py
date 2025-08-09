"""
Dataset Visualizer
Ryan Denny

The following program reads in a CSV file on ohio unemployment rates
and then uses matplotlib to graph the data.

8/9/2025
"""

import matplotlib.pyplot as plt
from pathlib import Path
from datetime import datetime
import csv

path = Path("OHUR.csv")
lines = path.read_text(encoding="utf-8").splitlines()

reader = csv.reader(lines)
header = next(reader)

dates, rates = [], []

for row in reader:
    current_date = datetime.strptime(row[0], '%Y-%m-%d')
    dates.append(current_date)
    rates.append(float(row[1]))

fig, ax = plt.subplots()
ax.plot(dates, rates, color='red')

ax.set_title("Ohio Unemployment Rates")
ax.set_xlabel("Date")
ax.set_ylabel("Unemployment Rate")

fig.autofmt_xdate()

plt.show()