import copy
import random
import time

from . import solver
from .generator import generate_random_puzzle_by_difficulty

def print_board(board):
    for row in board:
        print(row)
    print()

def get_hint_for_puzzle(board):
    temp_board = copy.deepcopy(board)
    if not solver.solve_with_best_cell(temp_board):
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
    if row < 0 or row > 8 or col < 0 or col > 8:
        return "Invalid"
    if board[row][col] != 0:
        return "Filled"
    temp_board = copy.deepcopy(board)
    if not solver.solve_with_best_cell(temp_board):
        return "Invalid"
    return temp_board[row][col]

def compare_solvers(board):
    solver.steps = 0
    temp_board1 = copy.deepcopy(board)
    start = time.perf_counter()
    solver.solve_with_normal_cell(temp_board1)
    end = time.perf_counter()
    print(f"Normal Cell Solver: Time taken: {end - start:.6f} seconds, Steps: {solver.steps}")
    solver.steps = 0
    temp_board2 = copy.deepcopy(board)
    start = time.perf_counter()
    solver.solve_with_best_cell(temp_board2)
    end = time.perf_counter()
    print(f"Best Cell Solver: Time taken: {end - start:.6f} seconds, Steps: {solver.steps}")

def make_move(board, row, col, num):
    if row < 0 or row > 8 or col < 0 or col > 8 or num < 1 or num > 9:
        return False
    if board[row][col] != 0:
        return False
    elif solver.is_valid(board, row, col, num):
        board[row][col] = num
        return True
    return False

def undo_move(board, original_board, row, col):
    if row < 0 or row > 8 or col < 0 or col > 8:
        return False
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
        print("6. Compare solvers")
        print("7. Exit")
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
            solver.solve_with_best_cell(temp_board)
            print_board(temp_board)
            print("Puzzle solved successfully")

        elif choice == "6":
            compare_solvers(original_board)

        elif choice == "7":
            break

        else:
            print("Invalid choice")