# recursion on reverse a string
def reverse_string(s):
    if s == "":
        return s
    return reverse_string(s[1:]) + s[0]

print("Reverse of 'hello':", reverse_string("hello"))  # Output: 'olleh'
