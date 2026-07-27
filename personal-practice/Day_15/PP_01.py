# Create a Person class and Teacher class that inherits from it.

# Step 1: Define base class Person
class Person:
    def __init__(self, name, age):
        # Step 1a: What: constructor initializes 'name' and 'age'
        # Step 1b: Why: every person must have basic identity attributes
        # Step 1c: How: assigns values to self.name and self.age so each object has its own copy
        self.name = name
        self.age = age
        # Step 1d: Dry-run example: if name="Alice", age=30 -> self.name="Alice", self.age=30
        print(f"[Person.__init__] Created Person: {self.name}, {self.age} years old")

    def introduce(self):
        # Step 2a: What: prints a generic introduction
        # Step 2b: Why: base method to show how a Person can introduce themselves
        # Step 2c: How: accesses self.name and self.age
        print(f"[Person.introduce] Hi, I'm {self.name} and I'm {self.age} years old.")


# Step 3: Define derived class Teacher
class Teacher(Person):
    def __init__(self, name, age, subject):
        # Step 3a: What: Teacher constructor
        # Step 3b: Why: Teacher has everything Person has + subject
        # Step 3c: How: first call Person.__init__ to initialize name & age
        super().__init__(name, age)
        # Step 3d: Then add Teacher-specific attribute
        self.subject = subject
        # Dry-run: name="Bob", age=40, subject="Math" -> self.name="Bob", self.age=40, self.subject="Math"
        print(f"[Teacher.__init__] Created Teacher: {self.name}, teaches {self.subject}")

    def introduce(self):
        # Step 4a: What: override Person.introduce()
        # Step 4b: Why: Teacher introduction should include subject
        # Step 4c: How: uses self.name, self.age, self.subject
        print(f"[Teacher.introduce] I'm {self.name}, {self.age} years old, and I teach {self.subject}.")


# Step 5: Create objects and demonstrate
print("Step 5a: Creating Person object:")
p = Person("Alice", 30)  # calls Person.__init__
p.introduce()             # calls Person.introduce

print("\nStep 5b: Creating Teacher object:")
t = Teacher("Bob", 40, "Mathematics")  # calls Teacher.__init__ → calls Person.__init__ via super()
t.introduce()                         # calls overridden Teacher.introduce()

"""
📖 Paragraph Explanation:
- Step 1: Person.__init__ sets up basic identity. self.name and self.age are unique per object.
- Step 2: Person.introduce() prints simple intro using the stored attributes.
- Step 3: Teacher.__init__ calls Person.__init__ using super() to reuse code (name & age initialization),
         then adds self.subject for Teacher-specific info.
- Step 4: Teacher.introduce() overrides base method, providing richer behavior.
- Step 5: Creating objects:
    - Person("Alice", 30) → sets name & age, prints message
    - Teacher("Bob", 40, "Mathematics") → Person.__init__ runs first, then Teacher.__init__ adds subject
      → t.introduce() prints full teacher introduction
- Key learning: inheritance allows reusing code (super()), overriding lets child classes change behavior, 
  and instance variables are unique per object.
"""
