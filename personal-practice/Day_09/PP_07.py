# Use **kwargs to accept details of a student (name, age, roll) and print them.
# Step 1: Define function with **kwargs to accept keyword arguments
def student_details(**kwargs):
    # What: **kwargs collects named arguments into a dictionary
    # Why: Flexible to accept any student details
    # Effect: kwargs becomes a dict: {'name':'Alice', 'age':20, 'roll':101}

    print("Student details received (dictionary):", kwargs)

    # Step 2: Iterate and print key-value pairs
    for key, value in kwargs.items():
        print(f"{key}: {value}")

# Step 3: Call the function
student_details(name="Alice", age=20, roll=101)

"""
📖 Paragraph Explanation:

1. **kwargs collects all named arguments as a dictionary.
2. We print the dictionary to see all details received.
3. Using a loop, each key and value is printed for clarity.
4. Key learning: **kwargs allows flexible functions for named input parameters.
"""
