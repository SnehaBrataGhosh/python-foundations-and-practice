# Write a program with a default constructor and parameterized constructor.

# Show default constructor behavior and parameterized constructor options in Python

class Person:
    # Approach A: use default arguments in __init__ to support "default" and "parameterized" in one constructor
    def __init__(self, name="Unknown", age=0):
        # What: if caller supplies values, they are used; otherwise defaults apply
        # Why: Python doesn't support two separate __init__ overloads; defaults achieve similar result
        # How: attributes will contain either provided or default values
        self.name = name
        self.age = age
        print(f"[__init__] Person created: name={self.name}, age={self.age}")

    @classmethod
    def from_birth_year(cls, name, birth_year):
        # Extra example: alternative constructor implemented as a class method
        # What: takes birth_year and computes age relative to current year (simple example uses 2025)
        current_year = 2025
        age = current_year - birth_year
        # Why: shows how to provide alternate ways to construct an object
        # How: returns a new instance created via cls(...)
        return cls(name, age)


# Dry-run usage:
p_default = Person()  # uses default constructor: name="Unknown", age=0
p_param = Person("Eve", 30)  # parameterized: name="Eve", age=30

# Using the alternative constructor classmethod
p_alt = Person.from_birth_year("Frank", 1995)  # computes age and returns Person("Frank", 30)

"""
📖 Paragraph Explanation:
1. One __init__ with default parameter values can behave as a default constructor (no args) and parameterized constructor (args provided).
2. Alternative constructors can be implemented using @classmethod (from_birth_year) which compute/transform inputs and return cls(...) to produce an instance.
3. Dry-run:
   - Person() → name="Unknown", age=0
   - Person("Eve",30) → name="Eve", age=30
   - Person.from_birth_year("Frank",1995) → returns Person with computed age (2025-1995 = 30)
4. Key learning: Python favors a single constructor pattern with defaults and classmethods for alternative creation flows.
"""
