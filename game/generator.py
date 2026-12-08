import copy
import random

from solver import initialize_candidates, find_best_cell
from human_solver import logical_solve

# Helper function for solve_random function
def solve_random_helper(board, rows, cols, boxes):
    cell, candidates = find_best_cell(board, rows, cols, boxes)
    if cell is None:
        return True
    if not candidates:
        return False
    row, col = cell
    box = (row // 3) * 3 + (col // 3)
    numbers = list(candidates)
    random.shuffle(numbers)
    for num in numbers:
        board[row][col] = num
        rows[row].add(num)
        cols[col].add(num)
        boxes[box].add(num)
        if solve_random_helper(board, rows, cols, boxes):
            return True
        board[row][col] = 0
        rows[row].remove(num)
        cols[col].remove(num)
        boxes[box].remove(num)
    return False

# Generate a complete valid sudoku board using randomized backtracking
# Helper function for generate_random_puzzle function
def solve_random(board):
    used_numbers = initialize_candidates(board)
    if used_numbers is None:
        return False
    rows, cols, boxes = used_numbers
    return solve_random_helper(board, rows, cols, boxes)

# Helper function for count_solutions function
def count_solutions_helper(board, rows, cols, boxes):
    cell, candidates = find_best_cell(board, rows, cols, boxes)
    if cell is None:
        return 1
    if not candidates:
        return 0
    row, col = cell
    box = (row // 3) * 3 + (col // 3)
    count = 0
    for num in candidates:
        board[row][col] = num
        rows[row].add(num)
        cols[col].add(num)
        boxes[box].add(num)
        count += count_solutions_helper(board, rows, cols, boxes)
        board[row][col] = 0
        rows[row].remove(num)
        cols[col].remove(num)
        boxes[box].remove(num)
        if count > 1:
            return count
    return count

# Count the number of valid solutions for a given sudoku board
# Helper function for generate_random_puzzle function
def count_solutions(board):
    used_numbers = initialize_candidates(board)
    if used_numbers is None:
        return 0
    rows, cols, boxes = used_numbers
    return count_solutions_helper(board, rows, cols, boxes)

# Generate a complete sudoku board by keep a number removed only if it has a unique solution
# Helper function for generate_random_puzzle function
def generate_random_puzzle_helper():
    board = [[0 for _ in range(9)] for _ in range(9)]
    solve_random(board)
    used_numbers = initialize_candidates(board)
    rows, cols, boxes = used_numbers
    positions = [(i, j) for i in range(9) for j in range(9)]
    random.shuffle(positions)
    for i, j in positions:
        num = board[i][j]
        box = (i // 3) * 3 + (j // 3)
        board[i][j] = 0
        rows[i].remove(num)
        cols[j].remove(num)
        boxes[box].remove(num)
        if count_solutions_helper(board, rows, cols, boxes) != 1:
            board[i][j] = num
            rows[i].add(num)
            cols[j].add(num)
            boxes[box].add(num)
    return board

# Generate a puzzle based on the requested difficulty based on the hardest logical technique required to solve it
def generate_random_puzzle(difficulty):
    while True:
        board = generate_random_puzzle_helper()
        temp_board = copy.deepcopy(board)
        solved, techniques_used = logical_solve(temp_board)
        if difficulty == "Hard" and not solved:
            return board
        if not solved:
            continue
        if any(t in techniques_used for t in ["Pointing Pair", "Hidden Pair", "Naked Pair"]):
            level = "Medium"
        elif any(t in techniques_used for t in ["Naked Single", "Hidden Single"]):
            level = "Easy"
        else:
            continue
        if level == difficulty:
            return board