# Demonstrate multiple inheritance with Child inheriting from Father and Mother.
# Step 1: Define Father class
class Father:
    def __init__(self, father_name):
        # Step 1a: What: constructor initializes father's name
        # Step 1b: Why: every Father object should know his name
        # Step 1c: How: sets self.father_name to passed argument
        self.father_name = father_name
        print(f"[Father.__init__] Father created: {self.father_name}")

    def skills(self):
        # Step 1d: What: a method to show father's skills
        # Step 1e: Why: to demonstrate inheritance usage later
        print(f"[Father.skills] {self.father_name} has cooking skills.")


# Step 2: Define Mother class
class Mother:
    def __init__(self, mother_name):
        # Step 2a: What: constructor initializes mother's name
        self.mother_name = mother_name
        print(f"[Mother.__init__] Mother created: {self.mother_name}")

    def skills(self):
        # Step 2b: What: a method to show mother's skills
        print(f"[Mother.skills] {self.mother_name} has painting skills.")


# Step 3: Define Child class inheriting from Father & Mother
class Child(Father, Mother):
    def __init__(self, father_name, mother_name, child_name):
        # Step 3a: What: Child constructor initializes all names
        # Step 3b: Why: Child should have attributes from both parents
        # Step 3c: How: call parent constructors using super() carefully
        Father.__init__(self, father_name)
        Mother.__init__(self, mother_name)
        self.child_name = child_name
        print(f"[Child.__init__] Child created: {self.child_name}")

    def skills(self):
        # Step 3d: What: overrides parents’ skills method
        # Step 3e: Why: child can have combined or different skills
        print(f"[Child.skills] {self.child_name} inherits skills from parents:")
        Father.skills(self)
        Mother.skills(self)


# Step 4: Create a Child object and test
print("Step 4a: Creating a Child object:")
c = Child("John", "Mary", "Tommy")  # calls both parent constructors + Child.__init__
print("\nStep 4b: Calling Child.skills():")
c.skills()  # calls overridden method which internally calls both parent methods

"""
📖 Paragraph Explanation:
1. Father and Mother are base classes, each with their own constructor and skills method.
2. Child inherits from both Father & Mother (multiple inheritance).
3. Child.__init__ explicitly calls Father.__init__ and Mother.__init__ to ensure both parent attributes are initialized.
4. Child.skills() overrides parent methods but internally calls Father.skills() and Mother.skills() to demonstrate combining behaviors.
5. Dry-run:
   - c = Child("John", "Mary", "Tommy") 
       - Father.__init__ sets father_name="John"
       - Mother.__init__ sets mother_name="Mary"
       - Child.__init__ sets child_name="Tommy"
   - c.skills() prints child's combined skills
6. Key learning: Multiple inheritance allows a child to combine attributes & methods from more than one parent.
"""
