# Import datetime module and print current date and time.
# Step 1: Import datetime module
import datetime
# datetime module provides date, time, and datetime classes.

# Step 2: Get current date and time
current_dt = datetime.datetime.now()
# What: datetime.now() returns current local date and time
# Effect: Stores in variable current_dt

print("Current date and time:", current_dt)

"""
📖 Paragraph Explanation:
1. datetime.datetime.now() fetches local date & time.
2. Useful for logging, timestamps, or scheduling.
3. Key learning: datetime module provides powerful date/time operations in Python.
"""
