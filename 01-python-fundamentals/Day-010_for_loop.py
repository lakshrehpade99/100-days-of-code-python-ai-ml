# Day 10: For Loop

word = input("Enter a word: ")
print("Letters in your word:")
for position, letter in enumerate(word, start=1):
    print(position, letter)



# Day 7's code to find out maximum/largest of three numbers can be also done by loop as follow:
numbers = []
for label in ("first", "second", "third"):
    numbers.append(float(input(f"Enter the {label} number: ")))
print("Largest number:", max(numbers))