# trying to make my first actual program (rock paper scissors game) with functions

import random
def play_game():
    print("This is an advanced rock, paper, scissors game.")
    options = ["rock", "paper", "scissors", "quit"]
    options2 = ["rock", "paper", "scissors"]
    choice = input("Do you want to play? ( yes / no ): ").lower()
    player_score = 0
    computer_score = 0
    while choice == 'yes':

        computer_choice = random.choice(options2)
        player_choice = (input("Enter rock, paper, or scissors or quit: ")).lower()
        while player_choice not in options:
            print("Invalid choice")
            player_choice = (input("Enter rock, paper, or scissors or quit: ")).lower()

        if player_choice == 'quit':
            print("Thanks for playing!")
            break

        print(f"You chose : {player_choice}")
        print(f"Computer chose : {computer_choice}")

        if player_choice == computer_choice:
            print("It's a TIE!")
            print(f"Player {player_score} : Computer {computer_score}")
        
        elif player_choice == 'rock' and computer_choice == 'scissors':
            print("Player WINS")
            player_score += 1
            print(f"Player {player_score} : Computer {computer_score}")


        elif player_choice == 'paper' and computer_choice == 'rock':
            print("Player WINS")
            player_score += 1
            print(f"Player {player_score} : Computer {computer_score}")


        elif player_choice == 'scissors' and computer_choice == 'paper':
            print("Player WINS!")
            player_score += 1
            print(f"Player {player_score} : Computer {computer_score}")

        else:
            print("Computer WINS!")
            computer_score += 1
            print(f"Player {player_score} : Computer {computer_score}")
    else:
        print("Come to play again sometime!")
        quit
    
play_game()



