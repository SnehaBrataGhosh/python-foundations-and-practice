# Write a program to check if a key exists in a dictionary.
def check_key():
    # Step 1: Create dictionary
    my_dict = {"name": "Alice", "age": 25, "city": "Paris"}

    print("Dictionary:", my_dict)

    # Step 2: Check if key exists
    key_to_check = "age"

    if key_to_check in my_dict:
        print(f"Key '{key_to_check}' exists with value:", my_dict[key_to_check])
    else:
        print(f"Key '{key_to_check}' does not exist.")


# Run function
check_key()

"""
📖 Paragraph Explanation:
1. We used the 'in' operator to check if a key is inside the dictionary.
2. For key "age", it exists and value=25.
3. Key learning: "in dict" checks keys only, not values.
"""
    