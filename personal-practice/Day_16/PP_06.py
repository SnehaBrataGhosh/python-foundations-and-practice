# Write a class Book with __str__ returning formatted details.

# Step 1: Define the Book class
class Book:
    def __init__(self, title, author, price):
        # What: Constructor initializes Book attributes
        # Why: Every Book needs a title, author, and price
        # How it affects variables: sets self.title, self.author, self.price
        self.title = title
        self.author = author
        self.price = price
        print(f"[__init__] Book created: {self.title} by {self.author}, Price: {self.price}")

    # Step 2: Override __str__ method
    def __str__(self):
        # What: Returns a readable string representation of the object
        # Why: Enables printing objects directly with human-friendly format
        # How it affects variables: does not change attributes, just returns formatted string
        return f"'{self.title}' by {self.author}, costs ${self.price}"

# Step 3: Create Book objects
print("Step 3: Creating Book objects")
b1 = Book("Python 101", "Alice", 300)
b2 = Book("Advanced Python", "Bob", 450)

# Step 4: Print objects to see __str__ in action
print("\nStep 4: Printing Book objects")
print(b1)  # Calls __str__
print(b2)  # Calls __str__

"""
📖 Paragraph Explanation:
1. The __str__ method allows custom string representation for objects.
2. Dry-run:
   - b1.__str__() → "'Python 101' by Alice, costs $300"
   - b2.__str__() → "'Advanced Python' by Bob, costs $450"
   - print(b1) internally calls b1.__str__()
3. Key learning:
   - __str__ improves readability when printing objects
   - Helps in debugging and logging
   - Overriding built-in dunder methods customizes object behavior
4. Note: Without __str__, print(b1) would display default: <__main__.Book object at 0x...>
"""
