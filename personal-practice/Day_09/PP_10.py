# Write a lambda function to sort a list of tuples by second element.
# Step 1: Define a list of tuples
tuples_list = [(1, 3), (4, 1), (2, 5), (3, 2)]
print("Original list of tuples:", tuples_list)

# Step 2: Sort using lambda on second element
sorted_list = sorted(tuples_list, key=lambda x: x[1])
# What: sorted() sorts the list based on a key function
# Why: lambda x: x[1] returns the second element of each tuple
# Effect: List is sorted according to the second element of each tuple

print("List sorted by second element:", sorted_list)

"""
📖 Paragraph Explanation:

1. sorted() function can take a key for custom sorting.
2. Lambda x: x[1] extracts the second element for comparison.
3. Useful when sorting complex structures (tuples, lists of dicts).
4. Key learning: Lambda functions are concise ways to define key functions.
"""
