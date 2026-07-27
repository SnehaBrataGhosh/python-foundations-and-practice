# Import calendar and display the calendar of 2025.
# Step 1: Import calendar module
import calendar
# Provides functions to work with calendars

# Step 2: Print calendar for 2025
cal_text = calendar.calendar(2025)
# What: calendar(2025) returns string with entire year's calendar
# Effect: Stores calendar in 'cal_text'

print("Calendar for 2025:\n")
print(cal_text)

"""
📖 Paragraph Explanation:
1. calendar module allows printing and computing calendar-related data.
2. calendar.calendar(year) returns the full year calendar as a string.
3. Useful for date planning and visualization.
"""
