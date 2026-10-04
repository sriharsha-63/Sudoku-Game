from .game import play_game

def main():
    print("Welcome to the Sudoku Game")
    print("1. Easy")
    print("2. Medium")
    print("3. Hard")
    choice = input("Choose difficulty (1-3): ")

    if choice == "1":
        difficulty = "Easy"

    elif choice == "2":
        difficulty = "Medium"

    elif choice == "3":
        difficulty = "Hard"

    else:
        print("Invalid choice")
        return
    
    play_game(difficulty)

if __name__ == "__main__":
    main()