# Day 06: Positive, Negative or Zero
number = float(input("Enter a number: "))

if number > 0:
    print("Positive number")
elif number < 0:
    print("Negative number")
else:
    print("The number is zero")

#Odd,even check
whole = int(number)
if whole == number:
    if whole % 2 == 0:
        print("It is also even.")
    else:
        print("It is also odd.")
else:
    print("It is not a whole number, so even/odd doesn't apply.")