# Read a CSV file using csv.reader() and print rows.

import csv  # CSV module helps read/write CSV files

# Open CSV file for reading
with open("data.csv", "r") as f:
    reader = csv.reader(f)  
    # csv.reader parses CSV file → each row is a list
    for row in reader:
        print(row)  
        # Prints each row as list of values

"""
📖 Paragraph Explanation:
1. csv.reader() parses file lines → splits by commas.
2. Iterating over reader gives each row as list.
3. Useful for data analysis, reports, or Excel-like operations.
"""
