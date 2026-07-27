# Demonstrate hybrid inheritance with 3–4 classes.

# Step 1: Define the base class
class Person:
    def __init__(self, name):
        # Step 1a: What: initialize Person object
        # Step 1b: Why: all humans have a name
        # Step 1c: How it affects variables: stores self.name
        self.name = name
        print(f"[Person.__init__] Person created: {self.name}")

    def greet(self):
        print(f"[Person.greet] Hello, I am {self.name}")

# Step 2: Define a class Student inheriting from Person
class Student(Person):
    def __init__(self, name, roll_no):
        # Step 2a: What: initialize Student object
        # Step 2b: Why: Student has name + roll_no
        # Step 2c: How it affects variables: stores self.roll_no
        super().__init__(name)  # Call Person.__init__
        self.roll_no = roll_no
        print(f"[Student.__init__] Student created: Roll No {self.roll_no}")

    def greet(self):
        print(f"[Student.greet] Hello, I am {self.name}, Roll No {self.roll_no}")

# Step 3: Define a class Teacher inheriting from Person
class Teacher(Person):
    def __init__(self, name, subject):
        # Step 3a: What: initialize Teacher object
        super().__init__(name)
        self.subject = subject
        print(f"[Teacher.__init__] Teacher created: Subject {self.subject}")

    def greet(self):
        print(f"[Teacher.greet] Hello, I am {self.name}, I teach {self.subject}")

# Step 4: Define a class TA (Teaching Assistant) inheriting from both Student and Teacher (Hybrid Inheritance)
class TA(Student, Teacher):
    def __init__(self, name, roll_no, subject):
        # Step 4a: What: initialize TA
        # Step 4b: Why: TA has student info + subject info
        # Step 4c: How it affects variables: combines Student and Teacher attributes
        super().__init__(name, roll_no)  # MRO ensures Student.__init__ is called first
        self.subject = subject
        print(f"[TA.__init__] TA created: {self.name}, Roll No {self.roll_no}, Subject {self.subject}")

    def greet(self):
        print(f"[TA.greet] Hello, I am {self.name}, Roll No {self.roll_no}, I assist in {self.subject}")

# Step 5: Create objects
print("Step 5: Creating Person, Student, Teacher, and TA objects")
p = Person("Alice")
s = Student("Bob", 101)
t = Teacher("Carol", "Math")
ta = TA("Dave", 102, "Physics")

# Step 6: Call greet() on all objects
print("\nStep 6: Calling greet() on all objects")
p.greet()
s.greet()
t.greet()
ta.greet()

# Step 7: Show MRO of TA
print("\nStep 7: Method Resolution Order of TA:")
for cls in TA.__mro__:
    print(cls)

"""
📖 Paragraph Explanation:
1. Person is the base class. Student and Teacher inherit from Person → hierarchical inheritance.
2. TA inherits from both Student and Teacher → hybrid inheritance.
3. Dry-run for TA:
   - TA.__init__ → calls super().__init__(name, roll_no)
   - Due to MRO (TA → Student → Teacher → Person → object), Student.__init__ runs first
   - Attributes: self.name, self.roll_no, self.subject are set
   - TA.greet() prints combined info
4. MRO ensures Python knows which constructor and method to call first in multiple inheritance.
5. Key learning:
   - Hybrid inheritance combines hierarchical + multiple inheritance.
   - super() follows MRO.
   - greet() overriding shows polymorphism.
   - This demonstrates complex real-world inheritance scenarios in OOP.
"""
