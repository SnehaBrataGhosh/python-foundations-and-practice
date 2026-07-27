# Write a program that imports a custom module twice — demonstrate how Python caches it (sys.modules).
import datetime  # Module for date and time functions

# Get today’s current date
today = datetime.date.today()  
# today() returns a date object like YYYY-MM-DD.

print("Today's date is:", today)  
# Prints current system date.

"""
📖 Paragraph Explanation:
1. datetime.date.today() fetches current date from system clock.
2. Output format: YYYY-MM-DD.
3. Key learning: datetime is essential for working with dates and times.
"""
