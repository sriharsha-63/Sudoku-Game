# Sudoku Generator

A sudoku project that can generate puzzles by difficulty, solves sudoku boards using recursive backtracking and provides interactive hints to the user through a desktop interface using Python and PySide6 library.


## Features

* Generate random sudoku puzzles by difficulty:
  * Easy
  * Medium
  * Hard
  * Expert
* Used human logical solving techniques such as naked singles, hidden singles, naked pairs, hidden pairs, pointing pairs, x-wings for puzzle difficulty classification.
* Validate sudoku moves according to sudoku rules.
* Solve sudoku using recursive backtracking.
* Used Minimum Remaining Values heuristic to select the empty cell which is having the least number of valid options.
* Count possible solutions to ensure generated puzzles have a unique solution.
* Get a hint for a specific cell.
* Get a hint for the entire puzzle.
* Play sudoku through a graphical desktop interface (GUI).
* GUI includes selection of cell, highlighting cells, making moves, undo moves, restarting...

## Project Structure

```text
sudoku-solver/
│
├── game/
│   ├── solver.py
│   ├── human_solver.py
│   ├── generator.py
│   └── gui.py
│
└── README.md
```

### solver.py

Contains the core sudoku-solving algorithms.

* Check whether a number can be placed in a cell.
* Find an empty cell using the MRV heuristic.
* Solve sudoku using recursive backtracking.
* Generate hints for individual cells and the entire puzzle.
* Make and undo moves.

### human_solver.py

Contains the human puzzle solving algorithms which are used for puzzle generation.

* Implemented naked singles and hidden singles for easier algorithms.
* Implemented naked pairs, hidden pairs, pointing pairs for medium algorithms.
* Implemented x-wing for difficult algorithms.

### generator.py

Contains the puzzle generation and difficulty classification algorithms.

* Generates a complete valid sudoku board using randomized backtracking.
* Removes cell values in random order and checks whether the puzzle still has exactly one solution.
* Generates puzzles according to the requested difficulty.
* Classify puzzles using the human puzzle solver algorithms.
* Classified puzzles as Easy, Medium, Hard and Expert.

### gui.py

Contains the graphical desktop application built using PySide6.

* Displays the main menu and difficulty menu.
* Generates a puzzle based on the selected difficulty.
* Maintain the current, original, solved sudoku boards.
* Allow players to select cells and enter numbers.
* Provide Undo, Cell Hint, Puzzle Hint, Solve.
* Displays the current game status.
* Allow players to view the solution of full puzzle.
* Allow players to restart the puzzle.
* Highlights the required cell and few other cells to increase focus.

## How to Run

1) Clone the Repository :

git clone https://github.com/sriharsha63/Sudoku-Game.git

2) Navigate to the project directory :

cd Sudoku-Generator

3) Install the required GUI dependency :

python -m pip install PySide6

4) Maintain the desktop display size to 100%.

5) Run the command from the current project root :

python -m game.gui

6) Then choose your prefered difficulty and start the game :
1. Easy
2. Medium
3. Hard
4. Expert

## Technologies

* Python
* PySide6
* Object Oriented Programming
* Recursion
* Backtracking
* Constraint Checking
* MRV Heuristic
* Logical Sudoku-Solving Algorithms
* Deep Copying
* Randomization
* Modular Programming
