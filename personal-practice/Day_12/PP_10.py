# Read data.json back into Python as a dictionary.


import json  # Step 1: Import JSON module

# Step 2: Open JSON file in read mode
with open("data.json", "r") as f:
    # f is a file object scoped inside 'with'
    data = json.load(f)  
    # json.load(f) reads JSON content and converts to Python dictionary
    # Dry-run:
    # JSON in file → {"name": "Alex", "age": 21, "role": "DevOps"}
    # Python dict created:
    # data["name"] = "Alex", data["age"] = 21, data["role"] = "DevOps"

# Step 3: Print data
print("Data read from JSON:", data)
# Output: Data read from JSON: {'name': 'Alex', 'age': 21, 'role': 'DevOps'}

"""
📖 Paragraph Explanation:
- json.load() deserializes JSON → Python object (dict here)
- Data can now be used programmatically inside Python
- Dry-run: each key-value from JSON file is mapped to dict in memory
- Key learning: JSON files can store structured info and be reloaded easily
"""
