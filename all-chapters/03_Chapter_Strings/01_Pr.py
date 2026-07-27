# in this program we are going to see slicing of string

text = "English dictionary"
# The other ways ofallocating stream
text2 = 'English dictionary'
text3 = '''English dictionar'''





# 1. Positive Slicing
pos_slice = text[0:7]  # "English"
print("1. Positive Slicing [0:7]        :", pos_slice)

# 2. Negative Slicing
neg_slice = text[-10:-1]  # "dictionar"
print("2. Negative Slicing [-10:-1]     :", neg_slice)

# 3. Skipping Characters (Every 2nd char)
skip_2 = text[::2]
print("3. Skipping every 2nd [::2]       :", skip_2)

# 4. Skipping Characters (Every 3rd char)
skip_3 = text[::3]
print("4. Skipping every 3rd [::3]       :", skip_3)

# 5. Reversed using slicing
reversed_text = text[::-1]
print("5. Full Reverse [::-1]            :", reversed_text)

# 6. Reversed with skipping
reverse_skip_2 = text[::-2]
print("6. Reverse with skip [::-2]       :", reverse_skip_2)




