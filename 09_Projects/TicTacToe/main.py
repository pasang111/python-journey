
def print_board(board):
    print()
    for row in board:
        print(" | ".join(row))
        print("-" * 9)


def check_winner(board, player):
    # Check rows
    for row in board:
        if all(cell == player for cell in row):
            return True

    # Check columns
    for col in range(3):
        if all(board[row][col] == player for row in range(3)):
            return True

    # Check diagonals
    if all(board[i][i] == player for i in range(3)):
        return True

    if all(board[i][2 - i] == player for i in range(3)):
        return True

    return False


def play_game():
    board = [[" " for _ in range(3)] for _ in range(3)]
    current_player = "X"

    print("Welcome to Tic-Tac-Toe!")
    print("Choose a position from 1 to 9.")

    while True:
        print_board(board)

        try:
            position = int(input(f"Player {current_player}, enter position: "))

            if position < 1 or position > 9:
                print("Please enter a number between 1 and 9.")
                continue

            row = (position - 1) // 3
            col = (position - 1) % 3

            if board[row][col] != " ":
                print("Position already taken! Try again.")
                continue

            board[row][col] = current_player

            if check_winner(board, current_player):
                print_board(board)
                print(f"Player {current_player} wins!")
                break

            if all(cell != " " for row in board for cell in row):
                print_board(board)
                print("It's a draw!")
                break

            # Switch player
            current_player = "O" if current_player == "X" else "X"

        except ValueError:
            print("Invalid input! Enter a number.")

play_game()
