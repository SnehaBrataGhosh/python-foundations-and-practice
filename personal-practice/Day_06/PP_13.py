# Create a nested dictionary for employees (id, name, dept) and print values.
def nested_dict_example():
    # Step 1: Create nested dictionary
    employees = {
        101: {"name": "Alice", "dept": "HR"},
        102: {"name": "Bob", "dept": "IT"},
        103: {"name": "Charlie", "dept": "Finance"}
    }

    print("Employees dictionary:", employees)

    # Step 2: Print individual values
    for emp_id, details in employees.items():
        print("Employee ID:", emp_id)
        print(" Name:", details["name"])
        print(" Department:", details["dept"])
        print("-----")


# Run function
nested_dict_example()

"""
📖 Paragraph Explanation:
1. A nested dictionary = dictionary inside dictionary.
   Example: 101 maps to another dict {"name":"Alice","dept":"HR"}.
2. We looped through employees and printed ID, name, department.
3. Key learning: Nested dicts allow structured data like records.
"""
