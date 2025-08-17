# Lesson 25 - Rock Paper Scissors

import random

player = None
comp = None
running = True
options = ("rock", "paper", "scissor")

while running:
    player = input("Please enter [rock], [paper] or [scissor].")
    while player not in options:
        print("Invalid response. Please enter again.")
        player = input("Please enter [rock], [paper] or [scissor].")
    computer = random.choice(options)
    print(f"Player:{player}, Computer:{computer}")
    if player == computer:
        print("Draw")
    elif player == "scissor" and computer == "paper" or player == "rock" and computer == "scissor" or player == "paper" and computer == "rock":
        print("Player wins.")
    elif player == "rock" and computer == "scissor":
        print("Player wins.")
    elif player == "paper" and computer == "rock":
        print("Player wins.")
    else:
        print("computer wins.")

    play_again = input("Play again? (yes/no)").lower()
    play_again_options = ("yes", "no")
    while play_again not in play_again_options:
        print("Invalid response. Please try again.")
        play_again = input("Play again? (yes/no)").lower()
    if play_again == "no":
        running = False

print("Thank you for plaing the game. Have a good day!")


