# Day 08: Simple Calculator

first = float(input("First number: "))
operator = input("Choose +, -, *, %, ** , or /: ").strip()
second = float(input("Second number: "))

if operator == "+":
    result = first + second
elif operator == "-":
    result = first - second
elif operator == "*":
    result = first * second
elif operator == "/":
    if second == 0:
        result = None
        print("Error: cannot divide by zero.")
    else:
        result = first / second

elif operator == "%":
    if second == 0:
        result = None
        print("Error: cannot take remainder by zero.")
    else:
        result = first % second
      
elif operator == "**":
    if first == 0 and second < 0:
        result = None
        print("Error: 0 cannot be raised to a negative power.")
    else:
        result = first ** second
  
else:
    result = None
    print("Unknown operator.")

if result is not None:
    print("Result:", result)