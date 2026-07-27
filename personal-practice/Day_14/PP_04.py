# Add a method get_details() in Student class.

# Q144: Add get_details() method in Student class (deep teaching)

class Student2:
    def __init__(self, name, age):
        # Initialize instance attributes
        self.name = name
        self.age = age

    def get_details(self):
        # What: returns a formatted string using instance attributes
        # Why: to provide a reusable representation of the object's state
        # How it affects variables: reads self.name and self.age (does not change them)
        details = f"Name: {self.name}, Age: {self.age}"
        # Return value allows caller to use or print the string
        return details

# Usage / dry-run:
stu = Student2("Clara", 19)
info = stu.get_details()  # calls method; details is constructed inside method and returned
print("Returned from get_details():", info)

"""
📖 Paragraph Explanation:
1. get_details() is an instance method that constructs and returns a string based on the instance's attributes.
2. The method reads self.name and self.age and formats them; it does not mutate object state.
3. Dry-run:
   - Creating stu sets stu.name="Clara", stu.age=19.
   - stu.get_details() returns "Name: Clara, Age: 19" which the caller prints.
4. Key learning: methods package behavior that operates on an object's data; returning values is often more flexible than printing inside the method.
"""
