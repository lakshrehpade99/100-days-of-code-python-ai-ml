# Day 17: String Operations
sentence = input("Enter a sentence: ")

print("Uppercase:", sentence.upper())
print("Lowercase:", sentence.lower())
print("Character count:", len(sentence))
print("Word count:", len(sentence.split()))
print("Reversed:", sentence[::-1])

word = sentence.lower().replace(" ", "")
print("Palindrome?", word == word[::-1])