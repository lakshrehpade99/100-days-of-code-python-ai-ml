# Day 007 - Largest of three numbers 
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
c = float(input("Enter third number: "))

if a>=b and a>=c:
  print(a,"is the largest number.")
elif b>=a and b>=c:
  print(b,"is the largest number.")
else:
  print(c,"is the largest number.")

# To find smallest number
if a<=b and a<=c:
  print(a,"is the smallest number.")
elif b<=a and b<=c:
  print(b,"is the smallest number.")
else:
  print(c,"is the smallest number.")

