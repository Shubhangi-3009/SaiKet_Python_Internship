# Guess The Number Game

import random


# computer generates random number

secret_number = random.randint(1, 100)


attempts = 0


print("-----------------------------")
print(" Welcome To Guess Number Game ")
print("-----------------------------")

print("Guess a number between 1 and 100")


while True:

    guess = int(input("Enter your guess: "))


    attempts = attempts + 1


    if guess < secret_number:

        print("Too Low! Try higher number")


    elif guess > secret_number:

        print("Too High! Try lower number")


    else:

        print("Congratulations!")
        print("You guessed the correct number")

        print(
            "Total Attempts:",
            attempts
        )

        break


print("Game Finished")
