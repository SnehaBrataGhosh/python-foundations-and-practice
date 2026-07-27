Chapter 4 – Lists and Tuples

Overview
This folder contains programs that practice Python’s main sequence containers: lists and tuples. It covers different ways to create them, common list methods, tuple operations, and small input-based exercises.

Concepts Covered
- Creating lists and tuples in different ways
- List comprehensions (basic example)
- Common list methods: append, insert, remove, pop, index, count, sort, reverse, copy, clear
- Tuple basics: immutability, index/count, membership checks
- Tuple operations: concatenation, repetition, looping, converting tuple → list → tuple
- Using sum() and count() on tuple values
- Collecting multiple user inputs into a list

Code Highlights
- A list “demo” script that shows multiple list creation styles and prints results of common list operations
- A tuple “demo” script showing how to create tuples and use built-in functions like len(), max(), min(), sum(), sorted(), all(), any()
- Practice problems:
  - Build a list of fruits from user input
  - Build a list of marks from user input
  - Sum elements of a tuple
  - Count zeros in a tuple using count()

Learning Outcome
I learned when to use lists vs tuples, how list methods change the list in-place, and how tuples are useful for fixed collections. I also practiced basic input handling and simple aggregation like sum() and count().

Notes
- The marks script uses sort without calling it (missing parentheses) and stores inputs as strings. A cleaner version would cast marks to int and call marks.sort().
