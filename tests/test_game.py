import copy
import unittest

from sudoku.game import (
    get_hint_for_cell,
    get_hint_for_puzzle,
    make_move,
    undo_move
)

class TestGame(unittest.TestCase):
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
        self.original_board = copy.deepcopy(self.board)

    def test_make_valid_move(self):
        result = make_move(
            self.board,
            0,
            2,
            4
        )
        self.assertTrue(result)
        self.assertEqual(self.board[0][2], 4)

    def test_make_invalid_move(self):
        result = make_move(
            self.board,
            0,
            2,
            5
        )
        self.assertFalse(result)
        self.assertEqual(self.board[0][2], 0)

    def test_make_move_on_filled_cell(self):
        result = make_move(
            self.board,
            0,
            0,
            4
        )
        self.assertFalse(result)

    def test_make_move_invalid_position(self):
        result = make_move(
            self.board,
            10,
            2,
            4
        )
        self.assertFalse(result)

    def test_make_move_invalid_number(self):
        result = make_move(
            self.board,
            0,
            2,
            10
        )
        self.assertFalse(result)

    def test_undo_move(self):
        make_move(
            self.board,
            0,
            2,
            4
        )
        result = undo_move(
            self.board,
            self.original_board,
            0,
            2
        )
        self.assertTrue(result)
        self.assertEqual(self.board[0][2], 0)

    def test_cannot_undo_given_cell(self):
        result = undo_move(
            self.board,
            self.original_board,
            0,
            0
        )
        self.assertFalse(result)

    def test_cell_hint(self):
        hint = get_hint_for_cell(
            self.board,
            0,
            2
        )
        self.assertEqual(hint, 4)

    def test_hint_for_filled_cell(self):
        hint = get_hint_for_cell(
            self.board,
            0,
            0
        )
        self.assertEqual(hint, "Filled")

    def test_hint_for_invalid_position(self):
        hint = get_hint_for_cell(
            self.board,
            10,
            2
        )
        self.assertEqual(hint, "Invalid")

    def test_puzzle_hint(self):
        hint = get_hint_for_puzzle(self.board)
        self.assertIsNotNone(hint)
        row, col, value = hint
        self.assertEqual(self.board[row][col], 0)
        self.assertTrue(1 <= value <= 9)

if __name__ == "__main__":
    unittest.main()