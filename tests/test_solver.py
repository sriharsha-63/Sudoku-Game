import copy
import unittest

from sudoku import solver

class TestSolver(unittest.TestCase):
    def setUp(self):
        self.board = [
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

        self.solution = [
            [5, 3, 4, 6, 7, 8, 9, 1, 2],
            [6, 7, 2, 1, 9, 5, 3, 4, 8],
            [1, 9, 8, 3, 4, 2, 5, 6, 7],

            [8, 5, 9, 7, 6, 1, 4, 2, 3],
            [4, 2, 6, 8, 5, 3, 7, 9, 1],
            [7, 1, 3, 9, 2, 4, 8, 5, 6],

            [9, 6, 1, 5, 3, 7, 2, 8, 4],
            [2, 8, 7, 4, 1, 9, 6, 3, 5],
            [3, 4, 5, 2, 8, 6, 1, 7, 9]
        ]

    def test_is_valid(self):
        self.assertTrue(
            solver.is_valid(self.board, 0, 2, 4)
        )
        self.assertFalse(
            solver.is_valid(self.board, 0, 2, 5)
        )


    def test_find_empty(self):
        result = solver.find_empty(self.board)
        self.assertEqual(result, (0, 2))


    def test_normal_solver(self):
        board = copy.deepcopy(self.board)
        solver.solve_with_normal_cell(board)
        self.assertEqual(board, self.solution)


    def test_best_cell_solver(self):
        board = copy.deepcopy(self.board)
        solver.solve_with_best_cell(board)
        self.assertEqual(board, self.solution)


    def test_solution_count(self):
        board = copy.deepcopy(self.board)
        count = solver.count_solutions(board)
        self.assertEqual(count, 1)

if __name__ == "__main__":
    unittest.main()