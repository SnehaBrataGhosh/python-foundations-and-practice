# Write a program that handles IndexError in list access.
# Step 1: Define a list
lst = [1, 2, 3]
print("List:", lst)

# Step 2: Try accessing an invalid index
try:
    print(lst[5])
    # What: Accessing index 5 which does not exist
    # Effect: Raises IndexError

# Step 3: Handle the exception
except IndexError:
    # What: Catches index out-of-range errors
    print("Error: Index out of range!")

"""
📖 Paragraph Explanation:

1. Accessing an element outside the list's bounds raises IndexError.
2. try-except allows safe handling of invalid indices.
3. Key learning: Always anticipate potential out-of-range access when working with lists.
"""
