# Day 16: Prime Number Checker
number = int(input("Enter an integer: "))

if number < 2:
    is_prime = False
else:
    is_prime = True
    for divisor in range(2, int(number ** 0.5) + 1):
        if number % divisor == 0:
            is_prime = False
            break

print(f"{number} is " + ("prime." if is_prime else "not prime."))