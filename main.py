
from validator import is_valid
from solver import solve_sudoku


def display_board(board):
    print("\n-------------------------")

    for row in board:
        print("|", end=" ")

        for num in row:
            if num == 0:
                print(".", end=" ")
            else:
                print(num, end=" ")

        print("|")

    print("-------------------------")


def validate_board(board):
    for row in range(9):
        for col in range(9):
            num = board[row][col]

            if num != 0:
                board[row][col] = 0
                valid = is_valid(board, row, col, num)
                board[row][col] = num

                if not valid:
                    return False

    return True


def get_user_board():
    board = []

    print("\nEnter your Sudoku puzzle.")
    print("Enter 9 digits per row.")
    print("Use 0 for empty cells.")
    print("Example: 530070000\n")

    for i in range(9):
        while True:
            row_input = input(f"Enter row {i + 1}: ").strip()

            if len(row_input) != 9 or not all(
                "0" <= ch <= "9" for ch in row_input
            ):
                print("Invalid input! Enter exactly 9 digits (0-9).")
                continue

            row = [int(ch) for ch in row_input]
            board.append(row)
            break

    return board


def main():
    print("========================================")
    print(" SUDOKU PUZZLE SOLVER AND VALIDATOR")
    print("========================================")

    board = get_user_board()

    print("\nYour Sudoku Puzzle:")
    display_board(board)

    if not validate_board(board):
        print("\nInvalid Sudoku puzzle!")
        print("Duplicate numbers found.")
        return

    print("\nValid Sudoku puzzle!")

    if solve_sudoku(board):
        print("\nSudoku solved successfully!")
        print("\nFinal Solution:")
        display_board(board)
    else:
        print("\nThis Sudoku puzzle has no solution.")


if __name__ == "__main__":
    main()
