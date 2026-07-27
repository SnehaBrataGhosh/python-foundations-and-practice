# Create a Student class with __init__, initialize name & age, and print them.

# Q142: Student class with __init__, initialize name & age, and print them

class Student:
    def __init__(self, name, age):
        # What: __init__ is the constructor, executed when a new Student object is created.
        # Why: to set up the new object with required initial data (name and age).
        # How it affects variables:
        #   - 'self' is the new object being created.
        #   - self.name and self.age become attributes stored inside that object.
        self.name = name   # store the passed-in name in the object
        self.age = age     # store the passed-in age in the object

        # Print to show constructor ran and the object was initialized.
        print(f"[__init__] Created Student -> name: {self.name}, age: {self.age}")

    def print_details(self):
        # What: instance method that uses the object's stored attributes.
        # Why: to demonstrate how to access and use instance attributes inside methods.
        # How it affects variables: reads self.name and self.age (no mutation).
        print(f"Student Details -> Name: {self.name}, Age: {self.age}")


# Dry-run / usage examples (deterministic calls)
s1 = Student("Alice", 20)  # triggers __init__: sets s1.name and s1.age, prints creation message
s2 = Student("Bob", 22)    # triggers __init__: sets s2.name and s2.age, prints creation message

# Call method to print details (shows attributes are stored)
s1.print_details()  # uses s1.name and s1.age
s2.print_details()  # uses s2.name and s2.age


"""
📖 Paragraph Explanation:
1. When s1 = Student("Alice", 20) runs, Python creates a new object and calls Student.__init__(s1, "Alice", 20).
   - Inside __init__, self.name = name stores "Alice" in s1.name.
   - self.age = age stores 20 in s1.age.
   - The constructor prints a message confirming initialization.
2. print_details() is an instance method — it accesses the attributes stored on the object (self.name/self.age)
   and prints them.
3. Dry-run summary:
   - s1 -> __init__ runs, prints created message, s1 has attributes name="Alice", age=20.
   - s2 -> likewise for Bob.
4. Key learning: __init__ is how objects are given initial state; instance methods read/use that state.
"""
