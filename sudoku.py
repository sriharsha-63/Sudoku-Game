import copy
import time
board=[
    [5, 3, 0, 0, 7, 0, 0, 0, 0],
    [6, 0, 0, 1, 9, 5, 0, 0, 0],
    [0, 9, 8, 0, 0, 0, 0, 6, 0],
    [8, 0, 0, 0, 6, 0, 0, 0, 3],
    [4, 0, 0, 8, 0, 3, 0, 0, 1],
    [7, 0, 0, 0, 2, 0, 0, 0, 6],
    [0, 6, 0, 0, 0, 0, 2, 8, 0], 
    [0, 0, 0, 4, 1, 9, 0, 0, 5],
    [0, 0, 0, 0, 8, 0, 0, 7, 9]
]
def print_board(board):
    for row in board:
        print(row)
    print()

def is_valid(board, row, col, num):
    if row>8 or col>8 or board[row][col]!=0:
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

def find_empty(board):
    for i in range(9):
        for j in range(9):
            if board[i][j]==0:
                return (i, j)
    return None

def find_best_empty(board):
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

def solve(board):
    global steps
    global backtracks
    steps += 1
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
            backtracks += 1
    return False

def solve_with_best_cell(board):
    global steps
    global backtracks
    steps += 1
    x = find_best_empty(board)
    if not x:
        return True
    row, col = x
    for num in range(1, 10):
        if is_valid(board, row, col, num):
            board[row][col] = num
            if solve_with_best_cell(board):
                return True
            board[row][col] = 0
            backtracks += 1
    return False

print_board(board)
steps = 0
backtracks = 0
board1 = copy.deepcopy(board)
start = time.perf_counter()
if solve(board1):
    end = time.perf_counter()
    print("Solved")
    print(f"Steps: {steps}")
    print(f"Backtracks: {backtracks}")
    print(f"Time: {end - start:.2f} seconds")
    steps = 0
    backtracks = 0
    board2 = copy.deepcopy(board)
    start = time.perf_counter()
    solve_with_best_cell(board2)
    end = time.perf_counter()
    print("Solved with best cell")
    print(f"Steps: {steps}")
    print(f"Backtracks: {backtracks}")
    print(f"Time: {end - start:.2f} seconds")
    print_board(board2)
else:
    print("No solution exists")