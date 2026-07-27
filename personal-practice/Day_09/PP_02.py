# Write a function that takes keyword arguments and prints them.
# Step 1: Define a function using **kwargs to accept keyword arguments
def print_student_details(**kwargs):
    # What: **kwargs allows the function to accept any number of keyword arguments
    # Why: Makes the function flexible for inputs with key-value pairs
    # Effect: Inside the function, 'kwargs' is a dictionary of all passed key-value pairs
    print("Received keyword arguments (as dictionary):", kwargs)

    # Step 2: Iterate through dictionary and print key-value pairs
    for key, value in kwargs.items():
        # What: kwargs.items() returns pairs of key and value
        # Why: To access and display each piece of information
        # Effect: For each iteration, 'key' and 'value' are assigned to current dictionary entry
        print(f"{key} : {value}")

# Step 3: Call the function with student details
print_student_details(name="Alice", age=20, roll=101)

"""
📖 Paragraph Explanation:

1. **kwargs collects keyword arguments into a dictionary.
2. We print the dictionary to see all received data.
3. Using a for loop over kwargs.items(), we print each key and value.
4. Key learning: **kwargs is useful for flexible functions that accept named parameters, making code more readable and adaptable.
"""
