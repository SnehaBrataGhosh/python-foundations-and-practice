# Show difference between class variable and instance variable with example.

# Q143: Difference between class variable and instance variable

class Classroom:
    # Class variable: defined in class body; shared by all instances unless shadowed.
    # What: one copy exists on the class object itself.
    # Why: used for data common to all instances (e.g., school name).
    # How it affects variables: Classroom.school_name is accessible via class or instance.
    school_name = "Greenwood High"

    def __init__(self, student_name):
        # Instance variable: unique per instance.
        # What: stored in object's attribute dictionary (self.__dict__).
        # Why: each student has their own name.
        # How it affects variables: self.student_name is independent for each object.
        self.student_name = student_name


# Dry-run: create two instances and inspect values
a = Classroom("Alice")
b = Classroom("Bob")

# Access class variable via class and instances
print("Class access:", Classroom.school_name)   # accesses class attribute directly
print("Instance a sees:", a.school_name)        # reads class attribute (fallback)
print("Instance b sees:", b.school_name)        # reads class attribute (fallback)

# Access instance variables
print("a.student_name:", a.student_name)  # "Alice"
print("b.student_name:", b.student_name)  # "Bob"

# Now modify instance variable of 'a' only
a.student_name = "Alicia"
print("After changing a.student_name -> a:", a.student_name, "| b:", b.student_name)

# Modify the class variable (affects all instances that haven't overridden it)
Classroom.school_name = "Oakridge Academy"
print("After changing class variable Classroom.school_name:")
print("Class:", Classroom.school_name)
print("a sees:", a.school_name)  # still reads class attribute (unless instance overrides)
print("b sees:", b.school_name)

# Shadowing the class variable inside instance 'b' (creating an instance attribute named same as class var)
b.school_name = "Local Branch"
print("After shadowing on instance b:")
print("Class:", Classroom.school_name)  # global class value unchanged
print("a.school_name (falls back to class):", a.school_name)
print("b.school_name (instance shadow):", b.school_name)

"""
📖 Paragraph Explanation:
1. Class variable (school_name) lives on the class object. It is shared by all instances by default.
2. Instance variables (student_name) live on each instance and are independent.
3. Changing Classroom.school_name updates the value seen by all instances that have no instance attribute with the same name.
4. Setting b.school_name creates an instance attribute that shadows the class variable for that object only.
5. Dry-run:
   - Initially: Classroom.school_name = "Greenwood High"
   - a.student_name = "Alice", b.student_name = "Bob"
   - Changing a.student_name affects only a.
   - Classroom.school_name = "Oakridge Academy" affects a and b (unless they shadow).
   - b.school_name = "Local Branch" creates an instance attribute so b now shows different value.
6. Key learning: use class variables for shared data, instance variables for per-object state. Shadowing can hide class variables at instance level.
"""
