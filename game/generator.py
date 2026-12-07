import copy
import random

from solver import is_valid, find_empty
from human_solver import logical_solve

# Generate a complete valid sudoku board using randomized backtracking
# Helper function for generate_random_puzzle function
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

# Count the number of valid solutions for a given sudoku board
# Helper function for generate_random_puzzle function
def count_solutions(board):
    x = find_empty(board)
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

# Generate a complete sudoku board by keep a number removed only if it has a unique solution
def generate_random_puzzle_helper():
    board = [[0 for _ in range(9)] for _ in range(9)]
    solve_random(board)
    positions = [(i, j) for i in range(9) for j in range(9)]
    random.shuffle(positions)
    for i, j in positions:
        temp = board[i][j]
        board[i][j] = 0
        if count_solutions(board) != 1:
            board[i][j] = temp
    return board

# Generate a puzzle based on the requested difficulty based on the hardest logical technique required to solve it
def generate_random_puzzle(difficulty):
    while True:
        board = generate_random_puzzle_helper()
        temp_board = copy.deepcopy(board)
        solved, techniques_used = logical_solve(temp_board)
        if difficulty == "Expert" and not solved:
            return board
        if not solved:
            continue
        if "X-Wing" in techniques_used:
            level = "Hard"
        elif any(t in techniques_used for t in ["Pointing Pair", "Hidden Pair", "Naked Pair"]):
            level = "Medium"
        elif any(t in techniques_used for t in ["Naked Single", "Hidden Single"]):
            level = "Easy"
        else:
            continue
        if level == difficulty:
            return board