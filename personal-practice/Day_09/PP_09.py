# Write a lambda function to filter even numbers from a list.
# Step 1: Define list
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print("Original list:", numbers)

# Step 2: Filter even numbers using lambda
even_numbers = list(filter(lambda x: x % 2 == 0, numbers))
# What: filter() applies lambda to each element and keeps True results
# Why: To extract even numbers
# Effect: even_numbers stores all elements divisible by 2

print("Even numbers:", even_numbers)

"""
📖 Paragraph Explanation:

1. filter(lambda x: x % 2 == 0, numbers) applies the lambda to each element.
2. If lambda returns True, element is kept.
3. Key learning: Lambda + filter is powerful for extracting data based on conditions.
"""
