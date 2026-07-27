# Write a Python program that imports statistics and calculates the mean and median of a list.

import statistics  # Module for statistics operations

data = [10, 20, 30, 40, 50]  
# List of numbers

mean_val = statistics.mean(data)  
# mean = (10+20+30+40+50)/5 = 150/5 = 30

median_val = statistics.median(data)  
# Median is middle value → 30

print("Mean:", mean_val)  
print("Median:", median_val)

"""
📖 Paragraph Explanation:
1. statistics module helps in quick statistical analysis.
2. mean(data) computes average.
3. median(data) finds middle element.
4. Key learning: Python’s standard library covers math & statistics built-in.
"""
