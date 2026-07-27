# Open with show us how to do create tuples and some funtions of tuples 

print("==== Different Ways to Create Tuples ====")

# 1. Empty tuple
empty_tuple = ()
print("1. Empty Tuple:", empty_tuple)

# 2. Tuple with elements
numbers = (1, 2, 3, 4, 5)
print("2. Tuple with numbers:", numbers)

# 3. Tuple with mixed data types
mixed = ("Apple", 3.14, False)
print("3. Mixed Data Tuple:", mixed)

# 4. Tuple from string using tuple()
char_tuple = tuple("Python")
print("4. Tuple from string:", char_tuple)

# 5. Tuple using tuple comprehension (via generator)
squares = tuple(x*x for x in range(1, 6))
print("5. Tuple comprehension (squares):", squares)

# 6. Tuple with single element (needs comma)
single = (42,)
print("6. Single element tuple:", single)





print("==== Tuple Creation ====")
tup = (10, 20, 30, 40, 20, 50)
print("Original Tuple:", tup)

print("\n==== Tuple Functions and Operations ====")

# 1. len()
print("1. Length of tuple:", len(tup))

# 2. index()
print("2. Index of first 20:", tup.index(20))

# 3. count()
print("3. Count of 20:", tup.count(20))

# 4. max()
print("4. Maximum value:", max(tup))

# 5. min()
print("5. Minimum value:", min(tup))

# 6. sum()
print("6. Sum of all elements:", sum(tup))

# 7. sorted()
print("7. Sorted tuple (returns list):", sorted(tup))

# 8. all() - returns True if all elements are true
print("8. all():", all(tup))  # All non-zero => True

# 9. any() - returns True if any one element is true
print("9. any():", any(tup))  # Any non-zero => True

# 10. Tuple concatenation
tup2 = (60, 70)
combined = tup + tup2
print("10. Concatenated Tuple:", combined)

# 11. Repetition
print("11. Repeated Tuple:", tup * 2)

# 12. Membership test
print("12. Is 30 in tuple?:", 30 in tup)

# 13. Looping with index
print("13. Looping with index:")
for i in range(len(tup)):
    print(f"Index {i} → Value {tup[i]}")

# 14. Tuple to list (for modification)
temp_list = list(tup)
temp_list.append(99)
tup_modified = tuple(temp_list)
print("14. Modified Tuple (converted to list and back):", tup_modified)

# 15. Nested tuples
nested = ((1, 2), (3, 4), (5, 6))
print("15. Nested Tuple:", nested)
print("Access nested value [1][1]:", nested[1][1])
