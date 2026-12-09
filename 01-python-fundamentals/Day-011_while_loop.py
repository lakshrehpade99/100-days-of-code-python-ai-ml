# Day 11: While Loop
secret = 7
guess = None
attempts = 0

while guess != secret:
    guess = int(input("Guess the number (1-10): "))
    attempts += 1
    if guess < secret:
        print("Too low!")
    elif guess > secret:
        print("Too high!")
    else:
        print(f"Correct! You needed {attempts} attempt(s).")