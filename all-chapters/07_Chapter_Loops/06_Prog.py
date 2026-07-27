# Using else with the loop
print("For loop with else:")

for i in range(1, 6):
    print(i, end=' ')
else:
    print("\nFor loop completed without break.")



print("\nWhile loop with else:")

i = 1
while i <= 5:
    print(i, end=' ')
    i += 1
else:
    print("\nWhile loop completed without break.")
