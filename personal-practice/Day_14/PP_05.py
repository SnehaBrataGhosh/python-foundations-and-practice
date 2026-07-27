# Show how constructors are automatically called.

# Demonstrate constructors (__init__) being called automatically

class DemoConstruct:
    def __init__(self, tag):
        # What: constructor prints when called
        # Why: to visibly demonstrate that __init__ ran at creation time
        self.tag = tag
        print(f"[__init__] DemoConstruct created with tag = {self.tag}")

    def action(self):
        print(f"[action] Doing something for {self.tag}")


# Dry-run: create objects and observe prints
print("Creating obj1...")
obj1 = DemoConstruct("first")   # __init__ runs automatically on creation
print("Now calling obj1.action()...")
obj1.action()

print("Creating obj2...")
obj2 = DemoConstruct("second")  # __init__ runs automatically again for new object
obj2.action()

"""
📖 Paragraph Explanation:
1. In Python, when you call ClassName(args...) the interpreter:
   a) allocates memory for a new object
   b) creates 'self' pointing to it
   c) calls ClassName.__init__(self, args...) automatically
2. The prints in __init__ show that constructor executed as soon as the object was instantiated.
3. Dry-run:
   - obj1 creation triggers __init__ print.
   - obj1.action() shows method can then use initialized state.
   - obj2 creation triggers its own __init__ call and print.
4. Key learning: constructors give each new object its initial state and run without you having to call them explicitly.
"""
