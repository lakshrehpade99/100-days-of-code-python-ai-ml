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