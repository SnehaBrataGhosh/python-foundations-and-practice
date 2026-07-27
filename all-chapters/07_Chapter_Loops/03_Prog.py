# In this programme we are going to print 5 different types of data types using while loop

# Data
my_list = [1, 2, 3]
my_tuple = ('a', 'b', 'c')
my_string = "Loop"
my_dict = {'name': 'John', 'age': 25}
my_set = {10, 20, 30}

# While loop with List
print("List elements:")
i = 0
while i < len(my_list):
    print(my_list[i])
    i += 1

# While loop with Tuple
print("\nTuple elements:")
i = 0
while i < len(my_tuple):
    print(my_tuple[i])
    i += 1

# While loop with String
print("\nString characters:")
i = 0
while i < len(my_string):
    print(my_string[i])
    i += 1

# While loop with Dictionary
print("\nDictionary keys and values:")
keys = list(my_dict.keys())
i = 0
while i < len(keys):
    key = keys[i]
    print(f"{key} -> {my_dict[key]}")
    i += 1

# While loop with Set
print("\nSet elements:")
set_list = list(my_set)
i = 0
while i < len(set_list):
    print(set_list[i])
    i += 1

