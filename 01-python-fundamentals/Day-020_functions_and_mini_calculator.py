# Day 20: Functions and Mini Calculator
def calculate(a, operator, b):
    if operator == "+":
        return a + b
    if operator == "-":
        return a - b
    if operator == "*":
        return a * b
    if operator == "/" and b != 0:
        return a / b
    raise ValueError("Unsupported operation or division by zero.")

try:
    x = float(input("First number: "))
    op = input("Operator (+, -, *, /): ")
    y = float(input("Second number: "))
    print("Result:", calculate(x, op, y))
except ValueError as error:
    print("Input error:", error)


#Extra
def is_prime(number):
    if number < 2:
        return False
    for divisor in range(2, int(number ** 0.5) + 1):
        if number % divisor == 0:
            return False
    return True

print(is_prime(17), is_prime(15))