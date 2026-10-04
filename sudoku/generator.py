import copy
import random

from . import solver

def generate_random_puzzle():
    board = [[0 for _ in range(9)] for _ in range(9)]
    solver.solve_random(board)
    positions = [(i, j) for i in range(9) for j in range(9)]
    random.shuffle(positions)
    for i, j in positions:
        temp = board[i][j]
        board[i][j] = 0
        temp_board = copy.deepcopy(board)
        if solver.count_solutions(temp_board) != 1:
            board[i][j] = temp
    return board

def generate_random_puzzle_by_difficulty(difficulty):
    while True:
        board = generate_random_puzzle()
        solver.steps = 0
        temp_board = copy.deepcopy(board)
        solver.solve_with_best_cell(temp_board)
        if solver.steps < 100 and difficulty == "Easy":
            return board
        elif solver.steps < 1000 and difficulty == "Medium":
            return board
        elif solver.steps >= 1000 and difficulty == "Hard":
            return board