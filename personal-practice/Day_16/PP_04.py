# Implement operator overloading for > in a Student class comparing marks.
# Step 1: Define the Student class
class Student:
    def __init__(self, name, marks):
        # What: Initialize Student object
        # Why: Each student has a name and marks
        # How it affects variables: sets self.name and self.marks
        self.name = name
        self.marks = marks
        print(f"[__init__] Student created: {self.name} with marks {self.marks}")

    # Step 2: Overload > operator using __gt__
    def __gt__(self, other):
        # What: Define how > operator works between two Student objects
        # Why: We want to compare students based on marks
        # How it affects variables: returns boolean, does not modify objects
        print(f"[__gt__] Comparing {self.name}({self.marks}) > {other.name}({other.marks})")
        return self.marks > other.marks

    # Step 3: __str__ method for readable print
    def __str__(self):
        return f"{self.name}: {self.marks} marks"

# Step 4: Create Student objects
print("Step 4: Creating Student objects")
s1 = Student("Alice", 85)
s2 = Student("Bob", 92)

# Step 5: Compare using overloaded >
print("\nStep 5: Comparing students using > operator")
if s1 > s2:
    print(f"{s1.name} scored more than {s2.name}")
else:
    print(f"{s2.name} scored more than {s1.name}")

"""
📖 Paragraph Explanation:
1. Operator overloading allows user-defined classes to support Python operators.
2. Dry-run:
   - s1 > s2 → triggers s1.__gt__(s2)
   - Compares 85 > 92 → False
   - if-else chooses s2 as higher scorer → prints: "Bob scored more than Alice"
3. Key learning:
   - __gt__ defines > behavior
   - Can implement other operators (__lt__, __eq__, __ge__) similarly
   - Enables natural syntax for custom objects
4. This demonstrates **polymorphism with operators** in OOP.
"""
