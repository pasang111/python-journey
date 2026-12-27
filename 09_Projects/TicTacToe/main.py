# Display the game board
def print_board(board):
    print()
    for row in board:
        print(" | ".join(row))
        print("-" * 9)


# Check if a player has won
def check_winner(board, player):
    # Check rows
    for row in board:
        if all(cell == player for cell in row):
            return True

    # Check columns
    for col in range(3):
        if all(board[row][col] == player for row in range(3)):
            return True

    # Check both diagonals
    if all(board[i][i] == player for i in range(3)):
        return True

    if all(board[i][2 - i] == player for i in range(3)):
        return True

    return False


# Main function to play the game
def play_game():
    # Create an empty 3x3 board
    board = [[" " for _ in range(3)] for _ in range(3)]

    # X starts the game
    current_player = "X"

    print("Welcome to Tic-Tac-Toe!")
    print("Choose a position from 1 to 9.")

    # Keep playing until someone wins or the game draws
    while True:
        print_board(board)

        try:
            # Get the player's position
            position = int(input(f"Player {current_player}, enter position: "))

            # Check if the position is valid
            if position < 1 or position > 9:
                print("Please enter a number between 1 and 9.")
                continue

            # Convert position into row and column
            row = (position - 1) // 3
            col = (position - 1) % 3

            # Check if the position is empty
            if board[row][col] != " ":
                print("Position already taken! Try again.")
                continue

            # Place the player's mark on the board
            board[row][col] = current_player

            # Check if the current player wins
            if check_winner(board, current_player):
                print_board(board)
                print(f"Player {current_player} wins!")
                break

            # Check if the board is full
            if all(cell != " " for row in board for cell in row):
                print_board(board)
                print("It's a draw!")
                break

            # Switch to the other player
            current_player = "O" if current_player == "X" else "X"

        # Handle non-numeric input
        except ValueError:
            print("Invalid input! Enter a number.")


# Start the game
play_game()
