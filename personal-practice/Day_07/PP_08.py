# Function using **kwargs to print key-value pairs.
def print_info(**kwargs):
    # Step 1: **kwargs collects key-value pairs into a dictionary
    print("Received key-value pairs:", kwargs)

    # Step 2: Loop through dictionary
    for key, value in kwargs.items():
        print(f"{key} → {value}")

# Example run
print_info(name="Alice", age=25, city="Paris")

"""
📖 Paragraph Explanation:
1. **kwargs allows passing named arguments that are packed into a dictionary.
2. We loop through the dictionary to access each key and its value.
3. Useful for flexible functions where parameters may vary.
"""
