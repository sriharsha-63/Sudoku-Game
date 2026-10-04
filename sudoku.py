import copy
import time
import random

def generate_random_puzzle():
    board = [[0 for _ in range(9)] for _ in range(9)]
    solve_random(board)
    positions = [(i, j) for i in range(9) for j in range(9)]
    random.shuffle(positions)
    for i, j in positions:
        temp = board[i][j]
        board[i][j] = 0
        temp_board = copy.deepcopy(board)
        if count_solutions(temp_board) != 1:
            board[i][j] = temp
    return board

def generate_random_puzzle_by_difficulty(difficulty):
    global steps
    while True:
        board = generate_random_puzzle()
        steps = 0
        temp_board = copy.deepcopy(board)
        solve_with_best_cell(temp_board)
        if steps < 100 and difficulty == "Easy":
            return board
        elif steps < 1000 and difficulty == "Medium":
            return board
        elif steps >= 1000 and difficulty == "Hard":
            return board

def print_board(board):
    for row in board:
        print(row)
    print()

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

def solve(board):
    global steps
    x = find_empty(board)
    if not x:
        return True
    row, col = x
    for num in range(1, 10):
        steps += 1
        if is_valid(board, row, col, num):
            board[row][col] = num
            if solve(board):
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

def get_hint_for_puzzle(board):
    temp_board = copy.deepcopy(board)
    if not solve_with_best_cell(temp_board):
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

def get_hint_for_cell(board, row, col):
    if board[row][col] != 0:
        return "Filled"
    temp_board = copy.deepcopy(board)
    if not solve_with_best_cell(temp_board):
        return "Invalid"
    return temp_board[row][col]

def make_move(board, row, col, num):
    if board[row][col] != 0:
        return False
    elif is_valid(board, row, col, num):
        board[row][col] = num
        return True
    return False

def undo_move(board, original_board, row, col):
    if original_board[row][col] != 0:
        return False
    if board[row][col] != 0:
        board[row][col] = 0
        return True
    return False

def play_game(difficulty):
    board = generate_random_puzzle_by_difficulty(difficulty)
    original_board = copy.deepcopy(board)
    while True:
        print_board(board)
        print("1. Make a move")
        print("2. Undo a move")
        print("3. Get a hint for a cell")
        print("4. Get a hint for the puzzle")
        print("5. Solve the puzzle")
        print("6. Exit")
        choice = input("Enter your choice: ")

        if choice == "1":
            row = int(input("Enter row (0-8): "))
            col = int(input("Enter column (0-8): "))
            num = int(input("Enter number (1-9): "))
            if make_move(board, row, col, num):
                print("Move made successfully")
            else:
                print("Invalid move")
        
        elif choice == "2":
            row = int(input("Enter row (0-8): "))
            col = int(input("Enter column (0-8): "))
            if undo_move(board, original_board, row, col):
                print("Move undone successfully")
            else:
                print("Invalid move to undo")
        
        elif choice == "3":
            row = int(input("Enter row (0-8): "))
            col = int(input("Enter column (0-8): "))
            hint = get_hint_for_cell(board, row, col)
            if hint == "Filled":
                print("Cell is already filled")
            elif hint == "Invalid":
                print("You have made an incorrect move")
            else:
                print(f"Hint: {hint}")

        elif choice == "4":
            hint = get_hint_for_puzzle(board)
            if hint is not None:
                print(f"Hint: {hint}")
            else:
                print("You have made an incorrect move")

        elif choice == "5":
            temp_board = copy.deepcopy(original_board)
            solve(temp_board)
            print_board(temp_board)
            print("Puzzle solved successfully")

        elif choice == "6":
            break

        else:
            print("Invalid choice")

def main():
    print("Welcome to the Sudoku Game")
    print("1. Easy")
    print("2. Medium")
    print("3. Hard")
    choice = input("Choose difficulty (1-3): ")
    if choice == "1":
        difficulty = "Easy"
    elif choice == "2":
        difficulty = "Medium"
    elif choice == "3":
        difficulty = "Hard"
    else:
        print("Invalid choice")
        return
    play_game(difficulty)

if __name__ == "__main__":
    main()
