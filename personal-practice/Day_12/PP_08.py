# Write a dictionary to a CSV file using csv.DictWriter.

import csv  # Step 1: Import the CSV module
# csv module provides functions to read/write CSV files.
# DictWriter lets us write dictionaries directly to CSV.

# Step 2: Prepare data as a list of dictionaries
data = [
    {"name": "Alex", "age": 21},
    {"name": "John", "age": 25}
]
# Dry-run visualization:
# data[0] = {"name":"Alex", "age":21}
# data[1] = {"name":"John", "age":25}
# Each dict will become a row in CSV.

# Step 3: Open file in write mode using 'with' (safe handling)
with open("output.csv", "w", newline="") as f:
    # "w" → write mode, overwrites if file exists
    # newline="" → prevents extra blank lines on Windows
    # f is file object we can write to
    
    # Step 4: Define CSV column names
    fieldnames = ["name", "age"]  
    # These are the headers and also used to map dictionary keys
    
    # Step 5: Create DictWriter object
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    # writer is now ready to write dictionaries into CSV using fieldnames order
    
    # Step 6: Write the header row
    writer.writeheader()
    # Creates first row: "name,age"
    
    # Step 7: Write all data rows
    writer.writerows(data)
    # Iterates through list of dictionaries:
    # 1st iteration: {"name":"Alex","age":21} → writes: Alex,21
    # 2nd iteration: {"name":"John","age":25} → writes: John,25

"""
📖 Paragraph Explanation:
- Each dictionary in 'data' becomes a row in the CSV.
- DictWriter ensures keys match the specified column headers.
- writeheader() adds the column names as first row.
- writerows() writes all dictionaries efficiently in order.
- Dry-run: output CSV:
    name,age
    Alex,21
    John,25
- Key learning: DictWriter automates writing structured data → much safer than manual formatting.
"""
