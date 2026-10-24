# Sudoku Solver & Generator

A Python-based Sudoku project that can generate puzzles by difficulty, solve Sudoku boards using backtracking, provide hints, undo moves, and compare different solving strategies.

## Features

* Generate random Sudoku puzzles with unique solutions
* Generate puzzles by difficulty:
  * Easy
  * Medium
  * Hard
* Validate Sudoku moves according to sudoku rules
* Solve Sudoku using recursive backtracking
* Solve using:
  * Normal Cell Solver : Selects the first available empty cell
  * Best Cell Solver : Selects the empty cell with the fewest valid candidate numbers
* Count solutions to ensure generated puzzles have a unique solution
* Get a hint for a specific cell
* Get a hint for the entire puzzle
* Undo previous moves
* Compare solver performance using:
  * Execution time
  * Number of steps

## Project Structure

```text
sudoku-solver/
│
├── sudoku/
│   ├── __init__.py
│   ├── solver.py
│   ├── generator.py
│   ├── game.py
│   └── main.py
│
├── tests/
│   ├── test_solver.py
│   ├── test_generator.py
│   └── test_game.py
│
└── README.md
```

### solver.py

Contains the core sudoku algorithms

* Check whether a number can be placed in a cell
* Find empty cells
* Find the best empty cell using fewest-candidate heuristic
* Solve Sudoku using normal and best-cell backtracking
* Generate a completely valid sudoku board using randomized number selection
* Count the number of possible solutions

### generator.py

Contains the puzzle generation algorithms

* Creates a complete valid Sudoku board
* Removes cell values in random order
* Checks whether the puzzle still has exactly one solution
* Uses solver performance to classify puzzles by difficulty
* Easy is fewer than 100 steps, Medium is fewer than 1000 steps and Hard is more than 1000 steps

### game.py

Contains the game-level operations

* Store the current sudoku board
* Preserve the original sudoku puzzle
* Make moves
* Undo moves
* Generate hints of two types
* Solve the puzzle
* Compare solver performance

### main.py

This is program entry-point.

* Displays the difficulty menu
* Reads the user's choice
* Creates the Sudoku game
* Starts the selected game

## How to Run

From the project root:  python -m sudoku.main

Then choose:
1. Easy
2. Medium
3. Hard

## Testing

The project includes automated unit tests for the main backend components.

Tests cover:

Sudoku validation and solving
Best-cell heuristic
Solution counting
Puzzle generation
Unique-solution checking
Valid and invalid moves
Undo functionality
Cell hints
Puzzle hints
Input validation

From the root: python -m unittest discover -s tests

A successful test run should end with:
OK

## Technologies

* Python
* Recursion
* Backtracking
* Constraint checking
* Heuristic-based search
* Deep copying
* Randomization
