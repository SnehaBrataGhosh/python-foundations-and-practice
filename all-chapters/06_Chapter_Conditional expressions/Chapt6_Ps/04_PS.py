# This program doesn't allow user name whose characters are 10 or above

username = "john123"

if len(username) < 10:
    print("Username is less than 10 characters")
else:
    print("Username is 10 or more characters")
