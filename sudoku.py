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

def is_valid(board, row, col, num):
    if row>8 or col>8 or board[row][col]!=0:
        return False
    for i in range(9):
        if board[row][i]==num:
            return False
    for i in range(9):
        if board[i][col]==num:
            return False
    x=3*((row)//3)
    y=3*((col)//3)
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

print_board(board)
if solve(board):
    print("Solved")
    print_board(board)
else:
    print("No solution exists")