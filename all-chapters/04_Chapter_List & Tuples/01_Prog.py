# In this program we are going to see about lists and its functions

print("==== Different Ways to Create Lists ====")

# 1. Empty list
empty_list = []
print("1. Empty List:", empty_list)

# 2. List with elements
numbers = [1, 2, 3, 4, 5]
print("2. List with numbers:", numbers)

# 3. List using range()
range_list = list(range(1, 6))
print("3. List from range():", range_list)

# 4. List with mixed data types
mixed = ["Apple", 3.14, True]
print("4. Mixed Data List:", mixed)

# 5. List from string (using list())
char_list = list("Python")
print("5. List from string:", char_list)

# 6. List using list comprehension
squares = [x*x for x in range(1, 6)]
print("6. List comprehension (squares):", squares)


print("\n==== Most Commonly Used List Functions ====")

# Use numbers list: [1, 2, 3, 4, 5]

# append()
numbers.append(6)
print("1. append(6):", numbers)

# insert()
numbers.insert(0, 0)
print("2. insert at beginning:", numbers)

# remove()
numbers.remove(3)
print("3. remove(3):", numbers)

# pop()
popped = numbers.pop()
print("4. pop():", popped, "=>", numbers)

# index()
index_of_4 = numbers.index(4)
print("5. index of 4:", index_of_4)

# count()
count_of_2 = numbers.count(2)
print("6. count of 2:", count_of_2)

# sort()
numbers.sort()
print("7. sort():", numbers)

# reverse()
numbers.reverse()
print("8. reverse():", numbers)

# copy()
copy_list = numbers.copy()
print("9. copy():", copy_list)

# clear()
copy_list.clear()
print("10. clear():", copy_list)
