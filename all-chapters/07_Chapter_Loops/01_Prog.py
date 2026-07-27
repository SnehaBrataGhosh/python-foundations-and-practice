# This programme shows different types of loops

# For loop to print numbers from 1 to 5
print("For loop:")
for i in range(1, 6):
    print(i, end=' ')
print()

# While loop to print numbers from 6 to 10
print("\nWhile loop:")
count = 6
while count <= 10:
    print(count, end=' ')
    count += 1
print()

# Nested loop to print a triangle pattern
print("\nNested for loop (pattern):")
for i in range(1, 4):
    for j in range(1, i + 1):
        print("*", end=' ')
    print()
