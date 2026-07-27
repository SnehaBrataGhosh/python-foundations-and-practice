# Create a class with __add__ to add two objects.

# Step 1: Define the Number class
class Number:
    def __init__(self, value):
        # What: Initialize a Number object with a single numeric value
        # Why: Each object needs a value to perform addition
        # How it affects variables: sets self.value
        self.value = value
        print(f"[__init__] Number object created with value: {self.value}")

    # Step 2: Overload + operator
    def __add__(self, other):
        # What: Defines behavior of + operator for Number objects
        # Why: Allows adding two Number objects directly
        # How it affects variables: returns a new Number object, originals remain unchanged
        new_value = self.value + other.value
        print(f"[__add__] Adding {self.value} + {other.value} = {new_value}")
        return Number(new_value)

    # Step 3: __str__ method for readable printing
    def __str__(self):
        return f"Number({self.value})"

# Step 4: Create Number objects
print("Step 4: Creating Number objects n1 and n2")
n1 = Number(10)
n2 = Number(25)

# Step 5: Add objects using + operator
print("\nStep 5: Adding n1 + n2 using overloaded +")
n3 = n1 + n2  # Calls n1.__add__(n2)
print("Result:", n3)

"""
📖 Paragraph Explanation:
1. Operator overloading allows + to work naturally on user-defined objects.
2. Dry-run:
   - n1.value = 10, n2.value = 25
   - n1 + n2 → triggers n1.__add__(n2)
   - Calculates 10 + 25 = 35
   - Returns Number(35)
3. Key learning:
   - __add__ enables natural arithmetic syntax for objects
   - Original objects remain unchanged; new object created
   - __str__ provides human-readable print output
4. This demonstrates polymorphism with operators and enhances object-oriented design.
"""
