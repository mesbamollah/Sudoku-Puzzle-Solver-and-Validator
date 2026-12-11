
def is_valid(board, row, col, num):

    
    for c in range(9):
        if board[row][c] == num:
            return False

    
    for r in range(9):
        if board[r][col] == num:
            return False

    
    start_row = (row // 3) * 3
    start_col = (col // 3) * 3

    for r in range(start_row, start_row + 3):
        for c in range(start_col, start_col + 3):
            if board[r][c] == num:
                return False

    return True
