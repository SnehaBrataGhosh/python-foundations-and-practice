# Show how to update attributes of an object after creation.

# Show how to update attributes after object creation

class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        print(f"[__init__] Book created: {self.title} by {self.author}")

# Create a Book object
b = Book("Old Title", "Author A")

# Direct attribute update
# What: assign new value to b.title
# Why: sometimes object's state needs to change over time
# How: this writes into the object's __dict__ replacing old value
b.title = "New Title"
print("[update] After direct assignment ->", b.title)

# Use setattr (built-in) to update attribute programmatically
# What: setattr(object, attribute_name, value) sets attribute dynamically
# Why: useful when attribute name is stored in a variable
setattr(b, "author", "Author B")
print("[update] After setattr ->", b.author)

# Adding a new attribute not defined in __init__
b.is_paperback = True
print("[update] Added new attribute is_paperback ->", b.is_paperback)

"""
📖 Paragraph Explanation:
1. Objects are mutable: you can change attributes after creation by direct assignment: b.title = "New Title".
2. setattr(b, "author", "Author B") demonstrates dynamic attribute setting (attribute name can be a variable).
3. You can add new attributes on the fly (b.is_paperback = True); they will appear in b.__dict__.
4. Dry-run:
   - Initially: b.title = "Old Title", b.author = "Author A"
   - After assignment: b.title = "New Title"
   - After setattr: b.author = "Author B"
   - After adding is_paperback: b.is_paperback = True
5. Key learning: instance attributes are flexible; update cautiously to keep objects consistent.
"""
