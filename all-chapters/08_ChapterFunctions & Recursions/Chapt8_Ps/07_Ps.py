# This program shows how to remove some word from the list

def remove_and_strip(word_list, target):
    cleaned_list = [word.strip() for word in word_list if word.strip() != target]
    return cleaned_list

words = ["  apple", "banana  ", "  cherry", "banana"]
print("After removal:", remove_and_strip(words, "banana"))
