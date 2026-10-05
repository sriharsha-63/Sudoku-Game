# Sudoku Solver & Generator

A Python-based Sudoku project that can generate puzzles by difficulty, solve Sudoku boards using backtracking, provide hints, undo moves, and compare different solving strategies.

## Features

* Generate random Sudoku puzzles
* Generate puzzles by difficulty:
  * Easy
  * Medium
  * Hard
* Validate Sudoku moves
* Solve Sudoku using backtracking
* Solve using:
  * Normal empty-cell selection
  * Best-cell selection i.e., fewest optioned candidate
* Count solutions to ensure generated puzzles have a unique solution
* Get a hint for a specific cell
* Get a hint for the entire puzzle
* Undo moves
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
* Find the best empty cell using fewest-optioned candidate
* Solve Sudoku using normal backtracking
* Solve Sudoku using best-cell selection
* Generate random solved boards
* Count the number of possible solutions

### generator.py

Contains the puzzle generation algorithms

* Creates a complete valid Sudoku board
* Removes values from the board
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
* Heuristics
* Deep copying
* Randomization

### Backtracking

1. Finds an empty cell.
2. Tries numbers from 1 to 9.
3. Checks whether the number is valid.
4. Places the number.
5. Recursively continues.
6. Backtracks when a choice leads to a dead end.

### Heuristics

1. The project compares two approaches
2. Normal Cell Solver & Best Cell Solver
3. The comparison records Execution time and Number of solver steps
4. This helps demonstrate how choosing a better search order can affect backtracking performance.

### Randomization

1. A completed valid sudoku board is generated using the random solver.
2. The positions of the cells are shuffled randomly.
Cells are removed in random order to create the puzzle.
3. After removing a value, the program checks whether the puzzle still has exactly one solution.
4. This creates different valid sudoku puzzles each time the program runs.
