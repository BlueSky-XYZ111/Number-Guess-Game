import random

def number_guessing_game() :

    n = random.randint(1,100)
    attempts = 0
    while True:
        guess = int(input("Enter your guess: "))
        attempts += 1 

        if guess > n :
            print("Too high ! Try again .")

        elif guess < n :
            print("Too low ! Try again .")

        else :
            print(f"Correct! You guessed the number in {attempts} attempts. ")
            break

number_guessing_game()