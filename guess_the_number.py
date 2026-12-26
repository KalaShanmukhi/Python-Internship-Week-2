import random

number = random.randint(1, 10)
tries = 0

while True:
    try:
        guess = int(input("Guess a number between 1 and 10: "))
    except ValueError:
        print("Please enter a whole number.")
        continue

    if guess < 1 or guess > 10:
        print("Out of range! Enter a number from 1 to 10.")
        continue

    tries = tries + 1

    if guess > number:
        print("Too high!")
    elif guess < number:
        print("Too low!")
    else:
        print("Correct! You guessed it.")
        print("Number of tries:", tries)
        print("The secret number was:", number)
        break
