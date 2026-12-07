import copy

from solver import print_board, get_hint_for_cell, get_hint_for_puzzle, make_move, undo_move, solve
from generator import generate_random_puzzle

# Run the sudoku game with the selected difficulty
def play_game(difficulty):
    print("Generating puzzle...")
    # Generate a puzzle and preserve its original state
    board = generate_random_puzzle(difficulty)
    original_board = copy.deepcopy(board)
    # Continue displaying the board and menu until the user exits
    while True:
        print_board(board)
        print("1. Make a move")
        print("2. Undo a move")
        print("3. Get a hint for a cell")
        print("4. Get a hint for the puzzle")
        print("5. Solve the puzzle")
        print("6. Exit")
        choice = input("Enter your choice: ")

        if choice == "1":
            row = int(input("Enter row (0-8): "))
            col = int(input("Enter column (0-8): "))
            num = int(input("Enter number (1-9): "))
            if make_move(board, row, col, num):
                print("Move made successfully")
            else:
                print("Invalid move")
        
        elif choice == "2":
            row = int(input("Enter row (0-8): "))
            col = int(input("Enter column (0-8): "))
            if undo_move(board, original_board, row, col):
                print("Move undone successfully")
            else:
                print("Invalid move to undo")
        
        elif choice == "3":
            row = int(input("Enter row (0-8): "))
            col = int(input("Enter column (0-8): "))
            hint = get_hint_for_cell(board, row, col)
            if hint == "Filled":
                print("Cell is already filled")
            elif hint == "Invalid":
                print("You have made an incorrect move")
            else:
                print(f"Hint: {hint}")

        elif choice == "4":
            hint = get_hint_for_puzzle(board)
            if hint is not None:
                print(f"Hint: {hint}")
            else:
                print("You have made an incorrect move")

        elif choice == "5":
            temp_board = copy.deepcopy(original_board)
            _ = solve(temp_board)
            print("Puzzle solved successfully")
            print_board(temp_board)

        elif choice == "6":
            break

        else:
            print("Invalid choice")

# Display the main menu and start the game based on user input
def main():
    print("Welcome to the Sudoku Game")
    print("1. Easy")
    print("2. Medium")
    print("3. Hard")
    print("4. Expert")
    choice = input("Choose difficulty (1-4): ")

    if choice == "1":
        difficulty = "Easy"

    elif choice == "2":
        difficulty = "Medium"

    elif choice == "3":
        difficulty = "Hard"

    elif choice == "4":
        difficulty = "Expert"

    else:
        print("Invalid choice")
        return
    
    play_game(difficulty)

# Run the main function if this script is executed directly
if __name__ == "__main__":
    main()