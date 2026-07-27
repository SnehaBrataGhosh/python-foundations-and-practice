# PS Programme we are going to use break pass and continue statement using for loop

print("Using for loop with break, continue, and pass:")

for i in range(1, 8):
    if i == 3:
        print("pass at", i)
        pass  # Does nothing, just a placeholder
    elif i == 5:
        print("continue at", i)
        continue  # Skips the rest of this iteration
    elif i == 7:
        print("break at", i)
        break  # Exits the loop completely
    print("Current number:", i)
