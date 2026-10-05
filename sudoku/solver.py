import random
steps = 0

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

def solve_with_normal_cell(board):
    global steps
    x = find_empty(board)
    if not x:
        return True
    row, col = x
    for num in range(1, 10):
        steps += 1
        if is_valid(board, row, col, num):
            board[row][col] = num
            if solve_with_normal_cell(board):
                return True
            board[row][col] = 0
    return False

def solve_with_best_cell(board):
    global steps
    x = find_best_empty(board)
    if not x:
        return True
    row, col = x
    for num in range(1, 10):
        steps += 1
        if is_valid(board, row, col, num):
            board[row][col] = num
            if solve_with_best_cell(board):
                return True
            board[row][col] = 0
    return False

def solve_random(board):
    x = find_empty(board)
    if not x:
        return True
    row, col = x
    numbers = list(range(1, 10))
    random.shuffle(numbers)
    for num in numbers:
        if is_valid(board, row, col, num):
            board[row][col] = num
            if solve_random(board):
                return True
            board[row][col] = 0
    return False

def count_solutions(board):
    x = find_best_empty(board)
    if not x:
        return 1
    row, col = x
    count = 0
    for num in range(1, 10):
        if is_valid(board, row, col, num):
            board[row][col] = num
            count += count_solutions(board)
            board[row][col] = 0
            if count > 1:
                return count
    return count