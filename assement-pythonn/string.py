# 2) Remove all the duplicate characters from a string using loop:

text = input("Enter a string: ")

word = ""

for char in text:
    if char not in word:
        word += char

print("Unique string:", word)