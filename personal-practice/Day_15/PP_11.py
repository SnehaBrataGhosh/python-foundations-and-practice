# Write an example showing isinstance() and issubclass().

# Step 1: Define a base class
class Person:
    def __init__(self, name):
        # Step 1a: What: store person's name
        # Step 1b: Why: initialization for Person objects
        # Step 1c: How it affects variables: self.name stores the input name
        self.name = name

# Step 2: Define a derived class
class Teacher(Person):
    def __init__(self, name, subject):
        # Step 2a: What: initialize Teacher object
        # Step 2b: Why: Teacher extends Person with subject info
        # Step 2c: How it affects variables: self.name from Person, self.subject added
        super().__init__(name)
        self.subject = subject

# Step 3: Create objects
print("Step 3: Creating Person and Teacher objects")
p1 = Person("Alice")
t1 = Teacher("Bob", "Math")

# Step 4: Demonstrate isinstance()
print("\nStep 4: Using isinstance()")
print(f"Is p1 an instance of Person? {isinstance(p1, Person)}")  # True
print(f"Is t1 an instance of Person? {isinstance(t1, Person)}")  # True, inheritance
print(f"Is t1 an instance of Teacher? {isinstance(t1, Teacher)}")  # True
print(f"Is p1 an instance of Teacher? {isinstance(p1, Teacher)}")  # False

# Step 5: Demonstrate issubclass()
print("\nStep 5: Using issubclass()")
print(f"Is Teacher subclass of Person? {issubclass(Teacher, Person)}")  # True
print(f"Is Person subclass of Teacher? {issubclass(Person, Teacher)}")  # False
print(f"Is Teacher subclass of object? {issubclass(Teacher, object)}")  # True

"""
📖 Paragraph Explanation:
1. Person is a base class; Teacher is derived from Person.
2. isinstance(obj, Class) checks if obj is an instance of Class or any subclass.
   - p1 → instance of Person → True
   - t1 → instance of Teacher → True
   - t1 → instance of Person → True (inheritance)
   - p1 → instance of Teacher → False
3. issubclass(Sub, Parent) checks if Sub inherits from Parent.
   - Teacher → subclass of Person → True
   - Person → subclass of Teacher → False
   - All classes ultimately inherit from object
4. Key learning:
   - isinstance() is runtime check for objects.
   - issubclass() is static check for class relationships.
   - Useful in polymorphism, type checking, and dynamic behavior control.
"""
