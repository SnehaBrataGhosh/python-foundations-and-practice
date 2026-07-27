# Write a program using lambda + map() to double each element in a list.
# Step 1: Define list
numbers = [1, 2, 3, 4, 5]
print("Original list:", numbers)

# Step 2: Use map() with lambda
doubled = list(map(lambda x: x*2, numbers))
# What: lambda x: x*2 doubles each number
# map() applies lambda to every element
# list() converts result to list

print("Doubled list:", doubled)

"""
📖 Paragraph Explanation:

1. map() applies a function to every element in a collection.
2. Lambda allows inline, concise function definition.
3. Key learning: Lambda + map simplifies element-wise transformations.
"""
