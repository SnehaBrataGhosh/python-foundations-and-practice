# Write a class that implements both __iter__ and __next__ (iterator protocol).

# Step 1: Define a class MyRange to mimic Python's range
class MyRange:
    def __init__(self, start, end):
        # What: Initialize start and end for iteration
        # Why: Store iteration boundaries in object
        # How it affects variables: self.start = current pointer, self.end = stopping value
        self.start = start
        self.end = end
        print(f"[__init__] MyRange created from {self.start} to {self.end}")

    # Step 2: Define __iter__ method
    def __iter__(self):
        # What: Returns the iterator object itself
        # Why: Required by iterator protocol
        # How it affects variables: can reset start pointer if needed; here we just return self
        print("[__iter__] Iterator requested")
        return self

    # Step 3: Define __next__ method
    def __next__(self):
        # What: Provides next value in iteration
        # Why: Called automatically in loops (for / next())
        if self.start < self.end:
            current = self.start
            self.start += 1
            print(f"[__next__] Returning {current}, next start will be {self.start}")
            return current
        else:
            print("[__next__] End reached, raising StopIteration")
            raise StopIteration  # Signals end of iteration

# Step 4: Create an iterator object
print("Step 4: Creating iterator object for MyRange(1, 5)")
my_iter = MyRange(1, 5)

# Step 5: Iterate using for loop (calls __iter__ and __next__ internally)
print("\nStep 5: Iterating with for loop")
for num in my_iter:
    print(f"Value: {num}")

# Step 6: Manual iteration using next()
print("\nStep 6: Manual iteration using next()")
my_iter2 = MyRange(10, 13)
iterator = iter(my_iter2)  # Calls __iter__()
while True:
    try:
        value = next(iterator)  # Calls __next__()
        print(f"Next value: {value}")
    except StopIteration:
        print("Iteration finished")
        break

"""
📖 Paragraph Explanation:
1. Iterator protocol requires __iter__ and __next__ methods.
   - __iter__ returns the iterator object (usually self)
   - __next__ returns next value or raises StopIteration
2. Dry-run of MyRange(1,5):
   - for num in my_iter → calls __iter__ once, then __next__ repeatedly:
       1 → 2 → 3 → 4, then StopIteration
3. Manual iteration demonstrates same mechanism with iter() and next()
4. Key learning:
   - Any class implementing __iter__ and __next__ can be iterated in for-loops
   - Python abstracts the iteration mechanics
   - StopIteration signals loop termination gracefully
5. Benefits:
   - Custom iteration behavior
   - Mimic built-in sequences like range(), list, etc.
"""
