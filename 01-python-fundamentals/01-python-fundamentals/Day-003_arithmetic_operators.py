#Day 03 - Arithmetic Operators 

num_1=float(input("Enter the first number: "))
num_2=float(input("Enter the second number: "))

print("Addition:", num_1 + num_2)
print("Subtraction:", num_1 - num_2)
print("Multiplication:", num_1 * num_2)
if num_2 !=0:
  print("Division:", num_1 / num_2)
  print("Floor Division:", num_1 // num_2)
  print("Remainder:", num_1 % num_2)
else:
  print("Division by zero is not allowed.")
print("Power:",num_1 ** num_2)


#Exercise Temperature Conversion Celsius to Fahrenheit

celsius = float(input("Temperature in Celsius: "))
print("Temperature in Fahrenheit:", celsius * 9 / 5 + 32)

#Exercise 2 Average of two numbers
first=float(input("Enter the first number: "))
second=float(input("Enter the second number: "))
print("Average of the two numbers:", (first+second) / 2)


