# Write a program to count the frequency of characters in a string using dictionary.
def char_frequency():
    # Step 1: Define a string
    text = "hello world"
    print("String:", text)

    # Step 2: Create empty dictionary for counts
    freq = {}

    # Step 3: Loop through each character
    for ch in text:
        # If character already exists → increase count
        if ch in freq:
            freq[ch] += 1
        # If new character → start count at 1
        else:
            freq[ch] = 1

    print("Character frequencies:", freq)


# Run function
char_frequency()

"""
📖 Paragraph Explanation:
1. We looped through "hello world" one character at a time.
2. For each char:
   - If seen before, increase its count.
   - If new, initialize count = 1.
3. Final dictionary shows frequency: {'h':1,'e':1,'l':3,'o':2,' ':1,'w':1,'r':1,'d':1}.
"""
