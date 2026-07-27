# A good program of Inheritance
# ===== 1. Super() Method Example =====
class Parent:
    def __init__(self, name):
        self.name = name
        print(f"Parent initialized for {self.name}")

class Child(Parent):
    def __init__(self, name, age):
        super().__init__(name)  # Call Parent constructor
        self.age = age
        print(f"Child initialized with age {self.age}")

print("=== Super Method Example ===")
obj1 = Child("Ranabir", 19)
print()

# ===== 2. Class Method Example =====
class Employee:
    company = "Microsoft"

    @classmethod
    def change_company(cls, new_company):
        cls.company = new_company

print("=== Class Method Example ===")
print("Before:", Employee.company)
Employee.change_company("Google")
print("After:", Employee.company)
print()

# ===== 3. @property, Getter & Setter Example =====
class Person:
    def __init__(self, name):
        self._name = name

    @property
    def name(self):  # Getter
        return self._name

    @name.setter
    def name(self, value):  # Setter
        if len(value) > 1:
            self._name = value
        else:
            print("Name too short!")

print("=== Property, Getter & Setter Example ===")
p = Person("Alice")
print("Name:", p.name)   # Getter
p.name = "Bob"           # Setter
print("Updated Name:", p.name)
p.name = "A"             # Invalid update
print()

# ===== 4. Operator Overloading Example =====
class Number:
    def __init__(self, value):
        self.value = value

    def __add__(self, other):
        return Number(self.value + other.value)

print("=== Operator Overloading Example ===")
n1 = Number(10)
n2 = Number(20)
n3 = n1 + n2  # Uses __add__()
print("Sum:", n3.value)
