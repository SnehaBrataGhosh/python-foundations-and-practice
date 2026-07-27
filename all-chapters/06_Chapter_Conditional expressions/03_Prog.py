# This program shows there is a possibility of multiple if statement
# Program to evaluate exam scores and overall performance

math = 85
science = 78
english = 90

print("\n=== Multiple Independent if Statements ===")
if math >= 50:
    print("Passed in Math")
else:
    print("Failed in Math")

if science >= 50:
    print("Passed in Science")
else:
    print("Failed in Science")

if english >= 50:
    print("Passed in English")
else:
    print("Failed in English")

print("\n=== if-elif-else Ladder for Overall Result ===")
total_passed = 0
if math >= 50:
    total_passed += 1
if science >= 50:
    total_passed += 1
if english >= 50:
    total_passed += 1

if total_passed == 3:
    print("Excellent! Passed all subjects.")
elif total_passed == 2:
    print("Good. Passed 2 subjects.")
elif total_passed == 1:
    print("Needs Improvement. Passed only 1 subject.")
else:
    print("Failed in all subjects.")
