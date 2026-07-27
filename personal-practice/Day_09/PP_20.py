# Write a program that handles KeyError in dictionary access.
# Step 1: Define a dictionary
d = {"a": 1, "b": 2}
print("Dictionary:", d)

# Step 2: Try accessing a missing key
try:
    print(d["c"])
    # What: Key "c" does not exist in dictionary
    # Effect: Raises KeyError

# Step 3: Handle the exception
except KeyError:
    print("Error: Key not found!")

"""
📖 Paragraph Explanation:

1. Accessing a non-existing key in a dictionary raises KeyError.
2. try-except prevents program crash and provides informative error messages.
3. Key learning: Safe dictionary access is essential in robust programs.
"""
