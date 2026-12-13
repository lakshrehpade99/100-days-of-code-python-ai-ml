# Day 15: Fibonacci Series
count = int(input("How many Fibonacci numbers? "))
if count < 1:
    print("Enter a count greater than zero.")
else:
    a, b = 0, 1
    series = []
    for _ in range(count):
        series.append(a)
        a, b = b, a + b
    print(series)