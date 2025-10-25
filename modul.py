import random

a = random.randint(1, 10)
b = random.randint(1, 11)
print(a)
print(b)

#random number 1 to 100, user to guess the number, if the guess is higher->print, if lower->print, equal->you won, display no. of attempts, 7 attempts-> display game over
import random

number = random.randint(1, 100)
attempts = 0
max_attempts = 7

print("Guess the number between 1 and 100")

while attempts < max_attempts:
    guess = int(input("Enter your guess(1-100): "))
    attempts += 1

    if guess < number:
        print("Too low!")
    elif guess > number:
        print("Too high!")
    else:
        print(f"You won in {attempts} attempts!")
        break
else:
    print(f"Game Over! The correct number was {number}.")