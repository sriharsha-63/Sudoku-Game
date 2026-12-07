# Sudoku Solver And Generator

A Python-based sudoku project that can generate puzzles by difficulty, solves sudoku boards using recursive backtracking and provides interactive hints to the user through a terminal interface.

## Features

* Generate random sudoku puzzles by difficulty:
  * Easy
  * Medium
  * Hard
* Validate sudoku moves according to sudoku rules.
* Solve sudoku using recursive backtracking.
* Used Minimum Remaining Values heuristic to select the empty cell with the fewest valid candidate numbers.
* Count possible solutions to ensure generated puzzles have a unique solution.
* Get a hint for a specific cell.
* Get a hint for the entire puzzle.
* Make and undo moves.
* Take the number of steps taken by the solver.

## Project Structure

```text
sudoku-solver/
│
├── game/
│   ├── solver.py
│   ├── generator.py
│   └── main.py
│
└── README.md
```

### solver.py

Contains the core sudoku-solving algorithms.

* Check whether a number can be placed in a cell.
* Find an empty cell using the MRV heuristic.
* Solve sudoku using recursive backtracking.
* Generate hints for individual cells and the entire puzzle.

### generator.py

Contains the puzzle generation algorithms.

* Generates a complete valid sudoku board using randomized backtracking.
* Removes cell values in random order and checks whether the puzzle still has exactly one solution.
* Generates puzzles according to the requested difficulty.
* Classify puzzles using the number of steps required by the solver.
* Easy is fewer than 500 steps, Medium is fewer than 1000 steps and Hard is more than 1000 steps

### game.py

Contains the game-interaction and game-level operations.

* Displays the difficulty menu
* Generates a puzzle based on the selected difficulty.
* Maintain the current and original sudoku boards.
* Allow players to make and undo moves.
* Provide two types of hints for the players.
* Allow players to solve the puzzle.
* Handle user input and display the updated board.

## How to Run

From the project root:  

cd game

python3 game.py

Then choose your prefered difficulty:
1. Easy
2. Medium
3. Hard

## Technologies

* Python
* Recursion
* Backtracking
* Constraint checking
* MRV heuristic
* Deep copying
* Randomization
* Modular programming
