# Write a class Employee with salary and method to increase salary.

# Employee with salary and increase_salary method

class Employee:
    def __init__(self, name, salary):
        # Store employee name and salary (salary as float for arithmetic)
        self.name = name
        self.salary = float(salary)
        print(f"[__init__] Employee {self.name} created with salary {self.salary}")

    def increase_salary(self, percent):
        # What: increase salary by a given percentage (e.g., percent=10 -> increase by 10%)
        # Why: simulate raises/promotions
        # How: mutate self.salary by adding percentage of current salary
        if percent < 0:
            raise ValueError("Percent must be non-negative")
        increment = self.salary * (percent / 100.0)
        self.salary += increment
        print(f"[increase_salary] {self.name}'s salary increased by {percent}% -> new salary {self.salary}")
        return self.salary

# Dry-run:
emp = Employee("Gina", 50000)
emp.increase_salary(10)   # salary becomes 55000.0
try:
    emp.increase_salary(-5)  # raises ValueError
except ValueError as e:
    print("[ERROR]", e)

"""
📖 Paragraph Explanation:
1. Employee.__init__ stores name and salary. Converting to float ensures arithmetic precision.
2. increase_salary(valid_percent) computes an increment and mutates self.salary.
3. Negative percentage is rejected by raising ValueError.
4. Dry-run:
   - Starting salary 50000.0
   - increase_salary(10) -> increment 5000.0 -> new salary 55000.0
   - increase_salary(-5) -> raises ValueError (caught).
5. Key learning: methods that mutate numeric state should validate inputs and return updated values.
"""
