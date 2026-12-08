import random

# Checks whether a number can be placed in a specific cell without violating sudoku rules
# Helper function for make_move function
def is_valid(board, row, col, num):
    if board[row][col] != 0:
        return False
    for i in range(9):
        if board[row][i] == num:
            return False
    for i in range(9):
        if board[i][col] == num:
            return False
    x = 3 * (row // 3)
    y = 3 * (col // 3)
    for i in range(x, x + 3):
        for j in range(y, y + 3):
            if board[i][j] == num:
                return False
    return True

# Initialize the candidates for each row, column, and box based on the current state of the board. This helps in quickly determining valid numbers for empty cells.
# Helper function for solve function
def initialize_candidates(board):
    rows = [set() for _ in range(9)]
    cols = [set() for _ in range(9)]
    boxes = [set() for _ in range(9)]
    for i in range(9):
        for j in range(9):
            num = board[i][j]
            if num == 0:
                continue
            if num < 1 or num > 9:
                return None
            box = (i // 3) * 3 + (j // 3)
            if num in rows[i] or num in cols[j] or num in boxes[box]:
                return None
            rows[i].add(num)
            cols[j].add(num)
            boxes[box].add(num)
    return rows, cols, boxes

# Finds the best empty cell using MRV heuristic
# MRV heuristic means that we choose the empty cell which is most constrained and thus having the least number of valid options
# This is because if we choose a cell with fewer options, it is more likely to lead to a solution faster and reduce the search space
# Helper function for solve function
def find_best_cell(board, rows, cols, boxes):
    best_cell = None
    best_candidates = None
    for i in range(9):
        for j in range(9):
            if board[i][j] == 0:
                box = (i // 3) * 3 + (j // 3)
                candidates = set(range(1, 10)) - (rows[i] | cols[j] | boxes[box])
                if not candidates:
                    return (i, j), set()
                if best_candidates is None or len(candidates) < len(best_candidates):
                    best_cell = (i, j)
                    best_candidates = candidates
    return best_cell, best_candidates

# Helper function for solve function
def solve_helper(board, rows, cols, boxes):
    cell, candidates = find_best_cell(board, rows, cols, boxes)
    if cell is None:
        return True
    if not candidates:
        return False
    row, col = cell
    box = (row // 3) * 3 + (col // 3)
    for num in sorted(candidates):
        board[row][col] = num
        rows[row].add(num)
        cols[col].add(num)
        boxes[box].add(num)
        if solve_helper(board, rows, cols, boxes):
            return True
        board[row][col] = 0
        rows[row].remove(num)
        cols[col].remove(num)
        boxes[box].remove(num)
    return False

# Solve the sudoku puzzle using backtracking and optimized MRV heuristic and precomputed sets for rows, columns, and boxes
def solve(board):
    used_numbers = initialize_candidates(board)
    if used_numbers is None:
        return False
    rows, cols, boxes = used_numbers
    return solve_helper(board, rows, cols, boxes)

# Solve a copy of the puzzle and provide a random empty cell along with its correct value as a hint
def get_hint_for_puzzle(board, solution):
    hint_cells = []
    for i in range(9):
        for j in range(9):
            if board[i][j] != solution[i][j]:
                hint_cells.append((i, j))
    if not hint_cells:
        return None
    row, col = random.choice(hint_cells)
    return (row, col, solution[row][col])

# Solve a copy of the puzzle and provide the correct value for a specific cell as a hint
def get_hint_for_cell(board, row, col, solution):
    if row < 0 or row > 8 or col < 0 or col > 8:
        return "Invalid"
    if board[row][col] == solution[row][col]:
        return "Filled"
    return solution[row][col]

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