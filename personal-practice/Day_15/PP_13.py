# Show multiple constructors using @classmethod.

# Step 1: Define the class with a default constructor
class Book:
    def __init__(self, title, author):
        # Step 1a: What: instance constructor (__init__)
        # Step 1b: Why: initializes object with title and author
        # Step 1c: How it affects variables: sets self.title and self.author
        self.title = title
        self.author = author
        print(f"[__init__] Book created: {self.title} by {self.author}")

    # Step 2: Define an alternative constructor using @classmethod
    @classmethod
    def from_string(cls, book_str):
        # Step 2a: What: alternative constructor that creates Book from string
        # Step 2b: Why: allows flexibility in creating objects
        # Step 2c: How it affects variables: splits string, passes values to __init__
        title, author = book_str.split('-')
        print(f"[from_string] Parsing book string: '{book_str}' -> title='{title}', author='{author}'")
        return cls(title.strip(), author.strip())  # calls __init__ internally

# Step 3: Create object using default constructor
print("Step 3: Creating book1 using default constructor")
book1 = Book("1984", "George Orwell")

# Step 4: Create object using alternative constructor
print("\nStep 4: Creating book2 using @classmethod constructor from string")
book2 = Book.from_string("Brave New World - Aldous Huxley")

"""
📖 Paragraph Explanation:
1. __init__ is the normal constructor called automatically when Book(title, author) is used.
2. @classmethod allows us to define alternative constructors that receive the class (cls) instead of an instance.
3. from_string(cls, book_str) demonstrates parsing a string to create a Book object.
4. Dry-run:
   - book1 = Book("1984", "George Orwell") → prints: "[__init__] Book created: 1984 by George Orwell"
   - book2 = Book.from_string("Brave New World - Aldous Huxley")
       - Parses string → title="Brave New World", author="Aldous Huxley"
       - Calls cls(...) → triggers __init__ → prints: "[__init__] Book created: Brave New World by Aldous Huxley"
5. Key learning:
   - Multiple constructors increase flexibility in object creation.
   - @classmethod constructors are ideal for alternative ways to instantiate objects.
   - cls ensures the constructor can create instances even if class is subclassed later.
"""
