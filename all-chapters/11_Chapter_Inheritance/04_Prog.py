#Super Method Example
class Parent:
    def __init__(self, name):
        self.name = name
        print(f"Parent initialized for {self.name}")

class Child(Parent):
    def __init__(self, name, age):
        super().__init__(name)  # Call parent constructor
        self.age = age
        print(f"Child initialized with age {self.age}")

obj = Child("Ranabir", 19)
