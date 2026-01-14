# this is a number guessing game with different difficulties and tallies number of guesses and scores.

import random
difficulties = [ "easy", "medium", "hard",  ]
difficulty = input("Choose difficulty:(easy, medium, hard):").lower()

if difficulty == 'easy':
    secret_number = random.randint(1, 15)
    print("I am thinking of a number between 1 and 15")
    print("YOU HAVE A MAX OF 5 TRIES")
    print("SCORE SYSTEM : RIGHT GUESS = +5 score, WRONG GUESS = -1 score")
    guesses = 0
    score = 0
    for x in range(1, 6):
        guess = int(input("Guess the number:"))
        if guess == secret_number:
            print("You guessed right!")
            score += 5
            guesses += 1
            break
        elif guess < secret_number:
            print("Too low! Try again")
            score -= 1
            guesses += 1
        elif guess > secret_number:
            print("Too high! try again!")
            score -= 1
            guesses += 1
        else:
            print("Uh OH! You are out of tries. Better luck next time!")
    print(f"GUESSES : {guesses}, SCORE : {score}")
    print(f"The secret number was {secret_number}")

elif difficulty == 'medium':
    secret_number = random.randint(1, 30)
    print("I am thinking of a number between 1 and 30")
    print("YOU HAVE A MAX OF 7 TRIES")
    print("SCORE SYSTEM : RIGHT GUESS = +5 score, WRONG GUESS = -1 score")
    for x in range(1, 8):
        guess = int(input("Guess the number:"))
        if guess == secret_number:
            print("You guessed right!")
            score += 5
            guesses += 1
            break
        elif guess < secret_number:
            print("Too low! Try again")
            score -= 1
            guesses += 1
        elif guess > secret_number:
            print("Too high! try again!")
            score -= 1
            guesses += 1
        else:
            print("Uh OH! You are out of tries. Better luck next time!")
    print(f"GUESSES : {guesses}, SCORE : {score}")
    print(f"The secret number was {secret_number}")

elif difficulty == 'hard':
    secret_number = random.randint(1, 50)
    print("I am thinking of a number between 1 and 50")
    print("YOU HAVE A MAX OF 10 TRIES")
    print("SCORE SYSTEM : RIGHT GUESS = +5 score, WRONG GUESS = -2 score")
    for x in range(1, 11):
        guess = int(input("Guess the number:"))
        if guess == secret_number:
            print("You guessed right!")
            score += 5
            guesses += 1
            break
        elif guess < secret_number:
            print("Too low! Try again")
            score -= 2
            guesses += 1
        elif guess > secret_number:
            print("Too high! try again!")
            score -= 2
            guesses += 1
        else:
            print("Uh OH! You are out of tries. Better luck next time!")
        print(f"GUESSES : {guesses}, SCORE : {score}")
        print(f"The secret number was {secret_number}")
        
if difficulty not in difficulties:
    print("Invalid difficulty")









