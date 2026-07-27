# Convert a Python dictionary into JSON and save it in data.json.


import json  # Step 1: Import JSON module
# JSON module converts Python objects to JSON format and vice versa

# Step 2: Create Python dictionary
info = {"name": "Alex", "age": 21, "role": "DevOps"}
# Dry-run visualization:
# info["name"] = "Alex"
# info["age"] = 21
# info["role"] = "DevOps"

# Step 3: Open file to write JSON
with open("data.json", "w") as f:
    # "w" → write mode, creates or overwrites file
    # f is the file object
    json.dump(info, f)  
    # Converts Python dict 'info' into JSON string and writes to file
    # Dry-run:
    # JSON text in file → {"name": "Alex", "age": 21, "role": "DevOps"}

"""
📖 Paragraph Explanation:
- json.dump() serializes Python dict → JSON and writes to file.
- Useful for storing config, data exchange between programs.
- Variables remain in Python (info) → data.json stores persistent representation.
- Key learning: Python <-> JSON conversion is straightforward with json module.
"""
