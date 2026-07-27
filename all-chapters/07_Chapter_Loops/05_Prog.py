# In this programme we are going to use pass break and continue statement using while loop

print("\nUsing while loop with break, continue, and pass:")

i = 1
while i <= 7:
    if i == 3:
        print("pass at", i)
        pass  # Placeholder, does nothing
    elif i == 5:
        print("continue at", i)
        i += 1
        continue  # Skip printing and go to next iteration
    elif i == 7:
        print("break at", i)
        break  # Exit loop
    print("Current number:", i)
    i += 1
