# Show polymorphism with built-in functions (len() on string & list).

# Step 1: Create a string and a list
my_string = "Hello World"
my_list = [10, 20, 30, 40, 50]

# Step 2: Use len() function on both
print("Step 2: Using len() on different data types")
string_length = len(my_string)
list_length = len(my_list)

# Step 3: Print results
print(f"Length of string '{my_string}' is {string_length}")
print(f"Length of list {my_list} is {list_length}")

"""
📖 Paragraph Explanation:
1. The built-in len() function is polymorphic:
   - It can operate on multiple data types (string, list, tuple, dict, etc.).
   - It calls the object's __len__() method internally.
2. Dry-run:
   - my_string = "Hello World" → __len__ returns 11
   - my_list = [10, 20, 30, 40, 50] → __len__ returns 5
3. Key learning:
   - len() demonstrates **compile-time polymorphism** for different data types.
   - Python allows the same function interface (len()) to work on multiple object types.
   - This is part of Python’s duck typing philosophy: “if it has __len__, it can be used with len()”.
"""
