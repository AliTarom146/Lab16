"""
Program: Ohio Unemployment Data
Author: Ali Tarom
Purpose: Read Ohio unemployment data from a CSV file and create
a line graph showing unemployment rates over time.
Starter Code: No starter code used.
Date: December, 2026
"""

import csv
from datetime import datetime
import matplotlib.pyplot as plt


# Store the dates and unemployment rates
dates = []
unemployment_rates = []

# Read the Ohio unemployment data
with open("OHUR.csv", "r", newline="") as csv_file:
    reader = csv.reader(csv_file)

    # Read the header row
    header = next(reader, None)

    if header is None:
        raise ValueError("The CSV file is empty.")

    date_index = None
    rate_index = None

    # Find the columns using enumerate()
    for index, column_name in enumerate(header):
        if column_name.strip().upper() == "DATE":
            date_index = index
        elif column_name.strip().upper() == "OHUR":
            rate_index = index

    if date_index is None or rate_index is None:
        raise ValueError("The required columns were not found.")

    # Read and convert each row
    for row_number, row in enumerate(reader, start=2):
        try:
            date = datetime.strptime(row[date_index].strip(), "%Y-%m-%d")
            rate = float(row[rate_index])

        except (ValueError, IndexError) as error:
            print(f"Skipping row {row_number}: {error}")
            continue

        dates.append(date)
        unemployment_rates.append(rate)

# Display information about the loaded data
if not dates:
    raise ValueError("No valid unemployment records were found.")

print(f"Records successfully loaded: {len(dates)}")
print(f"First date: {dates[0]}")
print(f"Last date: {dates[-1]}")

# Create a line graph of Ohio unemployment rates
plt.figure(figsize=(12, 6))

plt.plot(dates, unemployment_rates)

plt.title("Ohio Unemployment (by Month): 1976 - 2022")
plt.xlabel("Date")
plt.ylabel("Unemp Rate")

plt.grid(True)
plt.tight_layout()

# Save the graph as an image
plt.savefig("ohio_unemployment.png")

plt.show()