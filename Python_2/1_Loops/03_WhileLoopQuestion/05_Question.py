# Create a random number guessing game with python.

import random

num = random.randint(1, 10)

tries = 0

while True:
    guess = int(input("Please guess your number :-"))
    if num == guess:
        tries +=1
        print(f"Congratulations! You guessed the number is {tries} tries.")
        break
    elif num < guess:
        print("go a little lower")
        tries += 1

    elif num > guess:
        print("go a little higher")
        tries += 1
    else:
        tries +=1
        print("Sorry! The correct number was", num)