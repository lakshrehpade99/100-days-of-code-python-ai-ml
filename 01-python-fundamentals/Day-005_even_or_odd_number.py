# Day 05: Even or Odd Number with use of conditional statement (if-else)

number = int(input("Enter an integer: "))

if number % 2 == 0:
    print(number, "is even.")
else:
    print(number, "is odd.")

# number = 4
# output = 4 is even.

# number = 7
# output = 7 is odd.

# To check whether a number is divisible by any  number 
# for example we have taken here 5 , whether the number is divisible by 5
if number % 5 == 0:
    print(number, "is also divisible by 5.")