import copy
import unittest

from sudoku import solver
from sudoku.generator import generate_random_puzzle

class TestGenerator(unittest.TestCase):
    def test_generate_random_puzzle_size(self):
        board = generate_random_puzzle()
        self.assertEqual(len(board), 9)
        for row in board:
            self.assertEqual(len(row), 9)

    def test_generate_random_puzzle_has_empty_cells(self):
        board = generate_random_puzzle()
        empty_cells = 0
        for row in board:
            for value in row:
                if value == 0:
                    empty_cells += 1
        self.assertGreater(empty_cells, 0)

    def test_generate_random_puzzle_has_unique_solution(self):
        board = generate_random_puzzle()
        temp_board = copy.deepcopy(board)
        count = solver.count_solutions(temp_board)
        self.assertEqual(count, 1)

    def test_generate_random_puzzle_can_be_solved(self):
        board = generate_random_puzzle()
        temp_board = copy.deepcopy(board)
        solved = solver.solve_with_best_cell(temp_board)
        self.assertTrue(solved)

if __name__ == "__main__":

    unittest.main()