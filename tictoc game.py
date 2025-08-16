import random

def print_board(board):
    """Display the board."""
    print("\n")
    for row in board:
        print(" | ".join(row))
        print("-" * 9)
    print("\n")

def check_winner(board, player):
    """Check if the given player has won."""
    # Rows, columns, diagonals
    for row in board:
        if all(s == player for s in row):
            return True
    for col in range(3):
        if all(board[row][col] == player for row in range(3)):
            return True
    if all(board[i][i] == player for i in range(3)):
        return True
    if all(board[i][2-i] == player for i in range(3)):
        return True
    return False

def check_draw(board):
    """Check if the game is a draw."""
    return all(board[row][col] != " " for row in range(3) for col in range(3))

def player_move(board):
    """Get player input and update board."""
    while True:
        try:
            move = int(input("Enter your move (1-9): "))
            if move < 1 or move > 9:
                print("Invalid input. Enter 1–9.")
                continue
            row, col = divmod(move - 1, 3)
            if board[row][col] == " ":
                board[row][col] = "X"
                break
            else:
                print("Cell already taken. Try again.")
        except ValueError:
            print("Enter a valid number.")

def computer_move(board):
    """Computer chooses a random empty spot."""
    empty_cells = [(r, c) for r in range(3) for c in range(3) if board[r][c] == " "]
    move = random.choice(empty_cells)
    board[move[0]][move[1]] = "O"

def main():
    board = [[" " for _ in range(3)] for _ in range(3)]
    print("Welcome to Tic-Tac-Toe! You are X, computer is O.")
    print("Positions are numbered like this:")
    print("1 | 2 | 3")
    print("4 | 5 | 6")
    print("7 | 8 | 9\n")
    
    while True:
        print_board(board)
        
        # Player move
        player_move(board)
        if check_winner(board, "X"):
            print_board(board)
            print("🎉 You win!")
            break
        if check_draw(board):
            print_board(board)
            print("🤝 It's a draw!")
            break
        
        # Computer move
        computer_move(board)
        if check_winner(board, "O"):
            print_board(board)
            print("💻 Computer wins!")
            break
        if check_draw(board):
            print_board(board)
            print("🤝 It's a draw!")
            break

if __name__ == "__main__":
    main()
