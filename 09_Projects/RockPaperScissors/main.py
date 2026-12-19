
# Rock Paper Scissors Game
# Enhanced Beginner-Friendly Version

import random

# Available choices
choices = ["rock", "paper", "scissors"]

# Scoreboard
player1_score = 0
player2_score = 0
ties = 0


# Function to get valid player input
def get_choice(player):
    while True:
        choice = input(
            f"{player}, choose rock, paper, or scissors: "
        ).lower().strip()

        if choice in choices:
            return choice

        print("Invalid choice! Please try again.")


# Function to decide the winner
def check_winner(player1, player2):

    if player1 == player2:
        return "tie"

    elif (
        (player1 == "rock" and player2 == "scissors") or
        (player1 == "paper" and player2 == "rock") or
        (player1 == "scissors" and player2 == "paper")
    ):
        return "player1"

    else:
        return "player2"


# Function to display the scoreboard
def show_score():
    print("\n========== SCOREBOARD ==========")
    print(f"Player 1 wins : {player1_score}")
    print(f"Player 2 wins : {player2_score}")
    print(f"Ties          : {ties}")
    print("================================\n")


# Main game
def play_game():
    global player1_score, player2_score, ties

    print("\n================================")
    print("   ROCK PAPER SCISSORS GAME")
    print("================================")

    while True:

        # Get choices from both players
        player1 = get_choice("Player 1")
        player2 = get_choice("Player 2")

        print("\nPlayer 1 chose:", player1)
        print("Player 2 chose:", player2)

        # Determine the winner
        result = check_winner(player1, player2)

        if result == "tie":
            print("\nIt's a tie!")
            ties += 1

        elif result == "player1":
            print("\nPlayer 1 wins this round!")
            player1_score += 1

        else:
            print("\nPlayer 2 wins this round!")
            player2_score += 1

        # Display updated scores
        show_score()

        # Ask whether players want another round
        play_again = input(
            "Do you want to play again? (yes/no): "
        ).lower().strip()

        if play_again not in ["yes", "y"]:
            print("\n================================")
            print("       FINAL GAME RESULTS")
            print("================================")

            show_score()

            if player1_score > player2_score:
                print("Congratulations! Player 1 is the champion!")

            elif player2_score > player1_score:
                print("Congratulations! Player 2 is the champion!")

            else:
                print("The overall game is a draw!")

            print("\nThanks for playing!")
            break


# Start the game
play_game()
