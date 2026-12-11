# Day 13: Sum of Natural Numbers

limit = int(input("Enter a positive integer: "))
if limit < 1:
    print("Please enter a number greater than zero.")
else:
    total = sum(range(1, limit + 1))
    print(f"Sum from 1 to {limit} is {total}")

#Twist (extra)
total = 0
for i in range(1, limit + 1):
    total += i