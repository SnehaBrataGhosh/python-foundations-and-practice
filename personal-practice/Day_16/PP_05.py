# Demonstrate encapsulation with public, private, protected variables.

# Step 1: Define a class Employee
class Employee:
    def __init__(self, name, salary):
        # What: Initialize Employee object
        # Why: Each employee has a name and salary
        # How it affects variables: sets three types of attributes
        self.name = name          # Public attribute, accessible from anywhere
        self._department = "HR"   # Protected attribute, conventionally internal
        self.__salary = salary    # Private attribute, name mangling applied
        print(f"[__init__] Employee created: {self.name}, Dept: {self._department}, Salary: {self.__salary}")

    # Step 2: Method to display salary safely
    def get_salary(self):
        # What: Provide controlled access to private variable
        # Why: Demonstrates encapsulation
        # How it affects variables: returns self.__salary
        print(f"[get_salary] Salary of {self.name} is {self.__salary}")
        return self.__salary

# Step 3: Create Employee object
print("Step 3: Creating Employee object")
emp = Employee("Alice", 50000)

# Step 4: Access public variable
print("\nStep 4: Accessing public attribute")
print(emp.name)  # Works fine

# Step 5: Access protected variable (possible but not recommended)
print("\nStep 5: Accessing protected attribute")
print(emp._department)  # Works but by convention should not be accessed directly

# Step 6: Access private variable directly (will fail)
print("\nStep 6: Trying to access private attribute directly")
try:
    print(emp.__salary)  # Raises AttributeError
except AttributeError as e:
    print(f"Error: {e}")

# Step 7: Access private variable via getter method
print("\nStep 7: Accessing private attribute via getter method")
emp.get_salary()  # Correct way

"""
📖 Paragraph Explanation:
1. Encapsulation controls access to class attributes:
   - Public: accessible from anywhere
   - Protected (_var): accessible inside class & subclasses, conventionally internal
   - Private (__var): accessible only inside the class (name mangling: _ClassName__var)
2. Dry-run:
   - emp.name → "Alice"
   - emp._department → "HR" (accessible but should not be modified directly)
   - emp.__salary → AttributeError
   - emp.get_salary() → 50000
3. Key learning:
   - Encapsulation hides internal details
   - Provides controlled access via getter/setter methods
   - Helps in maintaining data integrity and abstraction
"""
