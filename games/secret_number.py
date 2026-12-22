"""Docstring is not empty anymore"""

import random

number = random.randint(1, 100)
guess = 0

print("Welcome to the secret number game!")

while guess != number:
    guess = int(input("Guess a number between 1 and 100: "))
    if guess < number:
        print("Too low! Try again.")
    elif guess > number:
        print("Too high! Try again.")
    else:
        print(f"Congrats! You've guessed the secret number {number}!")