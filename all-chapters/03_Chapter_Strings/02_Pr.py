#In this programme there will be few most used strength functions
text = "   Hello World! Welcome to Python Programming. Python is powerful.   "

# 1. len()
print("0. Length of string:", len(text))

# 2. lower()
print("1. Lowercase:", text.lower())

# 3. upper()
print("2. Uppercase:", text.upper())

# 4. capitalize()
print("3. Capitalized:", text.capitalize())

# 5. title()
print("4. Title Case:", text.title())

# 6. strip()
print("5. Stripped:", text.strip())

# 7. replace()
print("6. Replace 'Python' with 'Java':", text.replace("Python", "Java"))

# 8. find()
print("7. First index of 'Python':", text.find("Python"))

# 9. count()
print("8. Count of 'Python':", text.count("Python"))

# 10. split()
words = text.split()
print("9. Split into words:", words)

# 11. join()
joined = "-".join(words)
print("10. Joined with '-':", joined)

# 12. startswith()
print("11. Starts with '   Hello':", text.startswith("   Hello"))

# 13. endswith()
print("12. Ends with '.   ':", text.endswith(".   "))
