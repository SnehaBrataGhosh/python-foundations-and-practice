# Write a program to overload __eq__ (== operator).

# Step 1: Define the Student class
class Student:
    def __init__(self, name, marks):
        # What: Initialize a Student object
        # Why: Each student has a name and marks
        # How it affects variables: sets self.name and self.marks
        self.name = name
        self.marks = marks
        print(f"[__init__] Student created: {self.name} with marks {self.marks}")

    # Step 2: Overload == operator
    def __eq__(self, other):
        # What: Defines behavior of == operator for Student objects
        # Why: Compare students based on marks equality
        # How it affects variables: returns True or False; does not modify objects
        print(f"[__eq__] Comparing {self.name}({self.marks}) == {other.name}({other.marks})")
        return self.marks == other.marks

    # Step 3: __str__ for readable printing
    def __str__(self):
        return f"{self.name}: {self.marks} marks"

# Step 4: Create Student objects
print("Step 4: Creating Student objects")
s1 = Student("Alice", 85)
s2 = Student("Bob", 85)
s3 = Student("Charlie", 90)

# Step 5: Compare students using == operator
print("\nStep 5: Comparing students using == operator")
print(f"s1 == s2: {s1 == s2}")  # True, both have 85 marks
print(f"s1 == s3: {s1 == s3}")  # False, 85 != 90

"""
📖 Paragraph Explanation:
1. Operator overloading with __eq__ allows using == naturally on custom objects.
2. Dry-run:
   - s1 == s2 → triggers s1.__eq__(s2) → 85 == 85 → True
   - s1 == s3 → triggers s1.__eq__(s3) → 85 == 90 → False
3. Key learning:
   - __eq__ controls equality checks for objects
   - Enhances readability and allows consistent behavior with built-in types
   - Original objects remain unchanged
4. Demonstrates **polymorphism** in user-defined comparisons.
"""
