# In this programme we are going to print 5 different types of data types using for loop

# Data
my_list = [1, 2, 3]
my_tuple = ('a', 'b', 'c')
my_string = "Loop"
my_dict = {'name': 'John', 'age': 25}
my_set = {10, 20, 30}

# For loop with List
print("List elements:")
for item in my_list:
    print(item)

# For loop with Tuple
print("\nTuple elements:")
for item in my_tuple:
    print(item)

# For loop with String
print("\nString characters:")
for char in my_string:
    print(char)

# For loop with Dictionary
print("\nDictionary keys and values:")
for key in my_dict:
    print(f"{key} -> {my_dict[key]}")

# For loop with Set
print("\nSet elements:")
for item in my_set:
    print(item)
