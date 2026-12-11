
# Sudoku Puzzle Solver and Validator

## Project Description
This project is a Python-based Sudoku Puzzle Solver and Validator.
It accepts a Sudoku puzzle from the user, validates the puzzle,
and solves it automatically using the backtracking algorithm.

## Features
- Accepts a 9x9 Sudoku puzzle.
- Uses 0 to represent empty cells.
- Validates rows, columns and 3x3 boxes.
- Detects duplicate numbers.
- Solves valid puzzles using backtracking.
- Displays the completed Sudoku grid.

## Technologies Used
- Python 3
- Visual Studio Code

## Project Files
- main.py: Main application and user interaction.
- validator.py: Sudoku validation logic.
- solver.py: Backtracking algorithm.

## How to Run
1. Install Python.
2. Open the project folder in VS Code.
3. Open the terminal.
4. Execute:

   python main.py

5. Enter nine rows of nine digits each.
6. Use 0 for empty cells.

## Algorithm
The project uses recursive backtracking.
It finds an empty cell, tries numbers from 1 to 9,
checks whether each number is valid, and recursively
continues until the puzzle is solved or no solution exists.

## Conclusion
The project demonstrates Python functions, 2D lists,
nested loops, recursion, validation and backtracking.
