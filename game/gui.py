import sys
import copy

from PySide6.QtWidgets import (QApplication, QMainWindow, QWidget, QPushButton, QLabel, QVBoxLayout, QHBoxLayout, QGridLayout, QComboBox)
from PySide6.QtCore import Qt
from PySide6.QtGui import QShortcut, QKeySequence
from solver import (get_hint_for_cell, get_hint_for_puzzle,make_move, undo_move, solve)
from generator import generate_random_puzzle

class SudokuWindow(QMainWindow):
    # Initialize the sudoku application window and its initial settings
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Sudoku Game")
        self.resize(1100, 850)
        self.board = None
        self.original_board = None
        self.selected_cell = None
        self.solved = False
        self.cells = []
        self.undo_shortcut = QShortcut(QKeySequence(Qt.Key.Key_Backspace), self)
        self.undo_shortcut.setContext(Qt.ShortcutContext.WindowShortcut)
        self.undo_shortcut.activated.connect(self.undo)
        self.undo_shortcut.setEnabled(False)
        self.setStyleSheet("""
            QMainWindow {
                background-color: #EAF3FF;
            }
            QLabel {
                color: #173B68;
            }
            QPushButton {
                background-color: #2864B4;
                color: white;
                border: none;
                border-radius: 6px;
                padding: 9px;
                font-size: 15px;
            }
            QPushButton:hover {
                background-color: #194F98;
            }
            QComboBox {
                background-color: white;
                color: #173B68;
                border: 1px solid #8DB5E8;
                border-radius: 5px;
                padding: 7px;
                font-size: 15px;
            }
        """)
        self.main()

    # Display the main menu and allow the user to select a difficulty level
    def main(self):
        self.undo_shortcut.setEnabled(False)
        self.menu_widget = QWidget()
        layout = QVBoxLayout()
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.setSpacing(20)
        heading = QLabel("SUDOKU GAME")
        heading.setAlignment(Qt.AlignmentFlag.AlignCenter)
        heading.setStyleSheet("font-size: 36px; font-weight: bold;")
        subtitle = QLabel("Choose your difficulty")
        subtitle.setAlignment(Qt.AlignmentFlag.AlignCenter)
        subtitle.setStyleSheet("font-size: 18px;")
        self.difficulty_box = QComboBox()
        self.difficulty_box.addItems(["Easy", "Medium", "Hard", "Expert"])
        self.difficulty_box.setFixedWidth(220)
        start_button = QPushButton("Start Game")
        start_button.setFixedWidth(220)
        start_button.clicked.connect(self.start_game)
        layout.addWidget(heading)
        layout.addWidget(subtitle)
        layout.addWidget(self.difficulty_box)
        layout.addWidget(start_button)
        self.menu_widget.setLayout(layout)
        self.setCentralWidget(self.menu_widget)

    # Start a new game using the selected difficulty level
    def start_game(self):
        difficulty = self.difficulty_box.currentText()
        self.play_game(difficulty)

    # Set up the sudoku game screen and initialize the puzzle
    def play_game(self, difficulty):
        self.difficulty = difficulty
        self.board = generate_random_puzzle(difficulty)
        self.original_board = copy.deepcopy(self.board)
        self.solution = copy.deepcopy(self.board)
        solve(self.solution)
        self.current_board = copy.deepcopy(self.board)
        self.selected_cell = None
        self.solved = False
        self.undo_shortcut.setEnabled(True)
        self.game_widget = QWidget()
        main_layout = QVBoxLayout()
        heading = QLabel(f"SUDOKU - {difficulty.upper()}")
        heading.setAlignment(Qt.AlignmentFlag.AlignCenter)
        heading.setStyleSheet("font-size: 28px; font-weight: bold;")
        main_layout.addWidget(heading)
        self.create_grid(main_layout)
        number_layout = QHBoxLayout()
        for num in range(1, 10):
            button = QPushButton(str(num))
            button.setFixedSize(48, 42)
            button.clicked.connect(lambda checked=False, n=num: self.enter_number(n))
            number_layout.addWidget(button)
        main_layout.addLayout(number_layout)
        controls_layout = QHBoxLayout()
        undo_button = QPushButton("Undo")
        undo_button.clicked.connect(self.undo)
        cell_hint_button = QPushButton("Cell Hint")
        cell_hint_button.clicked.connect(self.cell_hint)
        puzzle_hint_button = QPushButton("Puzzle Hint")
        puzzle_hint_button.clicked.connect(self.puzzle_hint)
        solve_button = QPushButton("Solve")
        solve_button.clicked.connect(self.solve_puzzle)
        back_button = QPushButton("Main Menu")
        back_button.clicked.connect(self.main)
        controls = [undo_button, cell_hint_button, puzzle_hint_button, solve_button, back_button]
        for button in controls:
            controls_layout.addWidget(button)
        main_layout.addLayout(controls_layout)
        self.status_label = QLabel("Select a cell and enter a number.")
        self.status_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.status_label.setStyleSheet("font-size: 15px;")
        main_layout.addWidget(self.status_label)
        options_layout = QHBoxLayout()
        self.continue_button = QPushButton("Continue Playing")
        self.continue_button.clicked.connect(self.continue_game)
        self.continue_button.setVisible(False)
        self.restart_button = QPushButton("Restart Puzzle")
        self.restart_button.clicked.connect(self.restart_game)
        options_layout.addWidget(self.continue_button)
        options_layout.addWidget(self.restart_button)
        main_layout.addLayout(options_layout)
        self.game_widget.setLayout(main_layout)
        self.setCentralWidget(self.game_widget)
        self.render_board()

    # Create a 9x9 grid sudoku grid and its individual cells
    def create_grid(self, main_layout):
        grid = QGridLayout()
        grid.setSpacing(0)
        grid.setContentsMargins(0, 0, 0, 0)
        grid.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.cells = []
        for row in range(9):
            row_cells = []
            for col in range(9):
                button = QPushButton()
                button.setFixedSize(52, 52)
                button.setFocusPolicy(Qt.FocusPolicy.NoFocus)
                button.clicked.connect(lambda checked=False, r=row, c=col: self.select_cell(r, c))
                grid.addWidget(button, row, col)
                row_cells.append(button)
            self.cells.append(row_cells)
        main_layout.addLayout(grid)

    # Update the sudoku grid to display the current board and cell highlights
    def render_board(self):
        for row in range(9):
            for col in range(9):
                button = self.cells[row][col]
                value = self.board[row][col]
                button.setText(str(value) if value != 0 else "")
                if self.original_board[row][col] != 0:
                    text_color = "#173B68"
                    font_weight = "bold"
                else:
                    text_color = "#2864B4"
                    font_weight = "normal"
                background = "#FFFFFF"
                if self.selected_cell is not None:
                    selected_row, selected_col = self.selected_cell
                    if (row == selected_row or col == selected_col or (row // 3 == selected_row // 3 and col // 3 == selected_col // 3)):
                        background = "#DCEBFF"
                    if (row, col) == self.selected_cell:
                        background = "#9FC5F5"
                if (self.selected_cell is not None and self.board[self.selected_cell[0]][self.selected_cell[1]] != 0 and value == self.board[self.selected_cell[0]][self.selected_cell[1]]):
                    background = "#B9D6FA"
                left = 3 if col % 3 == 0 else 1
                top = 3 if row % 3 == 0 else 1
                right = 3 if col == 8 else (1 if col % 3 != 2 else 3)
                bottom = 3 if row == 8 else (1 if row % 3 != 2 else 3)
                button.setStyleSheet(f"""
                    QPushButton {{
                        background-color: {background};
                        color: {text_color};
                        font-size: 22px;
                        font-weight: {font_weight};
                        border-left: {left}px solid #315D91;
                        border-top: {top}px solid #315D91;
                        border-right: {right}px solid #315D91;
                        border-bottom: {bottom}px solid #315D91;
                        border-radius: 0px;
                        padding: 0px;
                    }}
                """)
                button.setEnabled(not self.solved)

    # Select a cell in the sudoku grid and highlight it
    def select_cell(self, row, col):
        self.selected_cell = (row, col)
        self.render_board()

    # Enter a number into the selected cell
    def enter_number(self, num):
        if self.selected_cell is None:
            self.status_label.setText("Select a cell first.")
            return
        row, col = self.selected_cell
        if self.solved:
            return
        if make_move(self.board, row, col, num):
            if self.board == self.solution:
                self.current_board = copy.deepcopy(self.board)
                self.solved = True
                self.status_label.setText("Congratulations! You solved the puzzle.")
                self.restart_button.setVisible(True)
            else:
                self.status_label.setText("Move made successfully.")
        else:
            self.status_label.setText("Invalid move.")
        self.render_board()

    # Undo the move made in the selected cell
    def undo(self):
        if self.selected_cell is None:
            self.status_label.setText("Select a cell first.")
            return
        row, col = self.selected_cell
        if undo_move(self.board, self.original_board, row, col):
            self.status_label.setText("Move undone successfully.")
        else:
            self.status_label.setText("Invalid move to undo.")
        self.render_board()

    # Provide a hint for the currently selected cell
    def cell_hint(self):
        if self.selected_cell is None:
            self.status_label.setText("Select a cell first.")
            return
        row, col = self.selected_cell
        hint = get_hint_for_cell(self.board, row, col, self.solution)
        if hint == "Filled":
            self.status_label.setText("Cell is already filled.")
        elif hint == "Invalid":
            self.status_label.setText("You have made an incorrect move.")
        else:
            self.status_label.setText(f"Hint: {hint}")

    # Provide a hint for a random cell
    def puzzle_hint(self):
        hint = get_hint_for_puzzle(self.board, self.solution)
        if hint is not None:
            row, col, num = hint
            self.selected_cell = (row, col)
            self.render_board()
            self.status_label.setText(f"Try placing the number {num} in the highlighted cell.")
        else:
            self.status_label.setText("You have made an incorrect move.")

    # Display the completed solution of the current puzzle
    def solve_puzzle(self):
            self.current_board = copy.deepcopy(self.board)
            self.board = copy.deepcopy(self.solution)
            self.solved = True
            self.status_label.setText("Puzzle solved!")
            self.continue_button.setVisible(True)
            self.restart_button.setVisible(True)
            self.render_board()

    # Restore the board to its state before solving and allow the user to continue playing
    def continue_game(self):
        self.board = copy.deepcopy(self.current_board)
        self.solved = False
        self.continue_button.setVisible(False)
        self.restart_button.setVisible(True)
        self.status_label.setText("Continue solving your puzzle.")
        self.render_board()

    # Restart the puzzle to its original state and allow the user to play again
    def restart_game(self):
        self.board = copy.deepcopy(self.original_board)
        self.current_board = copy.deepcopy(self.original_board)
        self.solved = False
        self.selected_cell = None
        self.continue_button.setVisible(False)
        self.restart_button.setVisible(True)
        self.status_label.setText("Puzzle restarted.")
        self.render_board()

    # Hnadle keyboard shortcuts during the game
    def keyPressEvent(self, event):
        if event.text() in "123456789" and event.text():
            self.enter_number(int(event.text()))
        else:
            super().keyPressEvent(event)

def main():
    app = QApplication(sys.argv)
    window = SudokuWindow()
    window.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()