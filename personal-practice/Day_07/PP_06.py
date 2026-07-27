# Function with keyword arguments.
def describe_person(name, age):
    # Step 1: Function expects 'name' and 'age'
    print(f"Name: {name}, Age: {age}")

# Example run using keyword arguments
describe_person(age=30, name="Bob")
# We can pass arguments in any order using keywords

"""
📖 Paragraph Explanation:
1. Keyword arguments allow specifying parameter names during function call.
2. They make code readable and flexible.
3. Python matches keywords to parameters, ignoring positional order.
"""
