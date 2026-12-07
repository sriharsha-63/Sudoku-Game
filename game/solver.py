import random
import copy

# Checks whether a number can be placed in a given cell without violating sudoku rules
# Helper function for solve function
def is_valid(board, row, col, num):
    if board[row][col]!=0:
        return False
    for i in range(9):
        if board[row][i]==num:
            return False
    for i in range(9):
        if board[i][col]==num:
            return False
    x = 3*((row)//3)
    y = 3*((col)//3)
    for i in range(x,x+3):
        for j in range(y,y+3):
            if board[i][j]==num:
                return False
    return True

# Find the empty cell using MRV heuristic
# MRV heuristic means that we choose the empty cell which is most constrained and thus having the least number of valid options
# This is because if we choose a cell with fewer options, it is more likely to lead to a solution faster and reduce the search space
# Helper function for solve function
def find_empty(board):
    x = 10
    best_cell = None
    for i in range(9):
        for j in range(9):
            if board[i][j]==0:
                count = 0
                for num in range(1, 10):
                    if is_valid(board, i, j, num):
                        count += 1
                if count < x:
                    x = count
                    best_cell = (i, j)
    return best_cell

# Solve the sudoku puzzle using backtracking and return the number of steps taken
def solve(board):
    x = find_empty(board)
    if not x:
        return True
    row, col = x
    for num in range(1, 10):
        if is_valid(board, row, col, num):
            board[row][col] = num
            if solve(board):
                return True
            board[row][col] = 0
    return False

# Display the sudoku board in a readable format
def print_board(board):
    print("+" + "-------+" * 3)
    for i, row in enumerate(board):
        print("|", end=" ")
        for j, num in enumerate(row):
            print(num if num != 0 else ".", end=" ")
            if (j + 1) % 3 == 0:
                print("|", end=" ")
        print()
        if (i + 1) % 3 == 0:
            print("+" + "-------+" * 3)

# Solve a copy of the puzzle and provide a random empty cell along with its correct value as a hint
def get_hint_for_puzzle(board):
    temp_board = copy.deepcopy(board)
    solved = solve(temp_board)
    if not solved:
        return None
    empty_cells = []
    for i in range(9):
        for j in range(9):
            if board[i][j] == 0:
                empty_cells.append((i, j))
    if not empty_cells:
        return None
    row, col = random.choice(empty_cells)
    return (row, col, temp_board[row][col])

# Solve a copy of the puzzle and provide the correct value for a specific cell as a hint
def get_hint_for_cell(board, row, col):
    if row < 0 or row > 8 or col < 0 or col > 8:
        return "Invalid"
    if board[row][col] != 0:
        return "Filled"
    temp_board = copy.deepcopy(board)
    solved = solve(temp_board)
    if not solved:
        return "Invalid"
    return temp_board[row][col]

# Validate and make a move on the board if it's valid
def make_move(board, row, col, num):
    if row < 0 or row > 8 or col < 0 or col > 8 or num < 1 or num > 9:
        return False
    if board[row][col] != 0:
        return False
    elif is_valid(board, row, col, num):
        board[row][col] = num
        return True
    return False

# Undo a move by resetting the cell to 0 if it was originally empty
def undo_move(board, original_board, row, col):
    if row < 0 or row > 8 or col < 0 or col > 8:
        return False
    if original_board[row][col] != 0:
        return False
    if board[row][col] != 0:
        board[row][col] = 0
        return True
    return False