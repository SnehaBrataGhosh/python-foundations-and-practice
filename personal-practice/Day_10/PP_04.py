# 109. Write a program to display today’s date using datetime.
# Step 1: Import datetime module
import datetime
# Effect: Gives access to date and time functions

# Step 2: Get today's date
today = datetime.date.today()
# What: date.today() returns current local date
# Effect: today stores current date (e.g., 2025-09-28)

print("Today's date is:", today)

"""
📖 Paragraph Explanation:

1. datetime module allows working with dates and times.
2. date.today() is commonly used to get current date for logs, timestamps, etc.
3. Key learning: datetime is essential for date-time operations.
"""
