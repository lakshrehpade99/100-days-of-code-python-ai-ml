# Day 12: Multiplication Table

number = int(input("Which table should I print? "))
for multiplier in range(1, 11):
    print(f"{number} x {multiplier} = {number * multiplier}")


#Twist (extra)
limit = int(input("Up to which number? "))
for multiplier in range(1, limit + 1):
