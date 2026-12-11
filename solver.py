
from validator import is_valid


def find_empty(board):
    for row in range(9):
        for col in range(9):
            if board[row][col] == 0:
                return row, col

    return None


def solve_sudoku(board):
    empty = find_empty(board)

  
    if empty is None:
        return True

    row, col = empty

    
    for num in range(1, 10):

        if is_valid(board, row, col, num):
            board[row][col] = num

            if solve_sudoku(board):
                return True

            
            board[row][col] = 0

    return False
