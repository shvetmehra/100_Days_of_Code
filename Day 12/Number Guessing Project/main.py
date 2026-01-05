from art import logo
import random
from pydoc import plainpager

print("Welcome to Number Guessing Project")
print("I'm thinking of a number between 1 and 100.")
level = input("Chose a difficulty. Type 'easy' or 'hard': \n").lower()
attempt = ""
if level == 'easy':
    attempt =10
elif level == 'hard':
    attempt =5
else:
    print("You Made a Invalid Choice")
print(attempt)

secret_number = random.randint(1,100)
print(secret_number)
player_guess = ""
while  player_guess != secret_number and attempt!=0:
    player_guess = int(input("guess my secret number: \n"))
    attempt-= 1
    if player_guess == secret_number:
        print("You have successfully guessed the right number")
        break
    elif player_guess > secret_number:
        print("Your number is higher than the secret number")
        print(f"Total attempt left", {attempt})

    elif player_guess < secret_number:
        print("Your number is lesser than the secret number")
        print(f"Total attempt left", {attempt})
    else:
        print("Wrong Choice")
if attempt == 0:
    print("Game Over")

