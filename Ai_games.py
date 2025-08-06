# ---------------- Import Required Libraries ----------------
import random                          # For AI to pick random moves when needed
from colorama import init, Fore, Style # For colorful text output in the terminal

# Initialize Colorama so colors reset automatically after each print
init(autoreset=True)


# ---------------- Function to Display the Board ----------------
def display_board(board):
    """
    This function prints the Tic-Tac-Toe board in a 3x3 grid format.
    Each cell is colored based on its content (X, O, or empty).
    """
    print()  # Add a blank line for readability

    # Inner function to color individual cells
    def colored(cell):
        if cell == 'X':
            return Fore.RED + cell + Style.RESET_ALL   # Red for X
        elif cell == 'O':
            return Fore.BLUE + cell + Style.RESET_ALL  # Blue for O
        else:
            return Fore.YELLOW + cell + Style.RESET_ALL # Yellow for available spots

    # Print each row of the board
    print(' ' + colored(board[0]) + ' | ' + colored(board[1]) + ' | ' + colored(board[2]))
    print(Fore.CYAN + '-----------' + Style.RESET_ALL)  # Separator line
    print(' ' + colored(board[3]) + ' | ' + colored(board[4]) + ' | ' + colored(board[5]))
    print(Fore.CYAN + '-----------' + Style.RESET_ALL)
    print(' ' + colored(board[6]) + ' | ' + colored(board[7]) + ' | ' + colored(board[8]))
    print()


# ---------------- Function for Player Symbol Choice ----------------
def player_choice():
    """
    Lets the player choose between X and O.
    Returns a tuple: (player_symbol, ai_symbol)
    """
    symbol = ''
    while symbol not in ['X', 'O']:
        symbol = input(Fore.GREEN + "Do you want to be X or O? " + Style.RESET_ALL).upper()

    # Assign opposite symbol to AI
    if symbol == 'X':
        return ('X', 'O')
    else:
        return ('O', 'X')


# ---------------- Function for Player's Move ----------------
def player_move(board, symbol):
    """
    Handles the player's input for their move.
    Ensures the move is valid (1-9 and not already taken).
    """
    move = -1
    while move not in range(1, 10) or not board[move - 1].isdigit():
        try:
            move = int(input("Enter your move (1-9): "))
            if move not in range(1, 10) or not board[move - 1].isdigit():
                print("Invalid move. Please try again.")
        except ValueError:
            print("Please enter a number between 1 and 9.")

    # Update the board with player's symbol
    board[move - 1] = symbol


# ---------------- Function for AI's Move ----------------
def ai_move(board, ai_symbol, player_symbol):
    """
    AI strategy:
    1. Try to win
    2. Block the player's winning move
    3. Choose a random move
    """

    # Step 1: Check for winning move
    for i in range(9):
        if board[i].isdigit():
            board_copy = board.copy()
            board_copy[i] = ai_symbol
            if check_win(board_copy, ai_symbol):
                board[i] = ai_symbol
                return

    # Step 2: Block player's winning move
    for i in range(9):
        if board[i].isdigit():
            board_copy = board.copy()
            board_copy[i] = player_symbol
            if check_win(board_copy, player_symbol):
                board[i] = ai_symbol
                return

    # Step 3: Choose a random move
    possible_moves = [i for i in range(9) if board[i].isdigit()]
    move = random.choice(possible_moves)
    board[move] = ai_symbol


# ---------------- Function to Check Win ----------------
def check_win(board, symbol):
    """
    Checks all winning conditions (rows, columns, diagonals).
    Returns True if the given symbol has a winning combination.
    """
    win_conditions = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),  # Horizontal
        (0, 3, 6), (1, 4, 7), (2, 5, 8),  # Vertical
        (0, 4, 8), (2, 4, 6)              # Diagonal
    ]

    for cond in win_conditions:
        if board[cond[0]] == board[cond[1]] == board[cond[2]] == symbol:
            return True
    return False


# ---------------- Function to Check if Board is Full ----------------
def check_full(board):
    """
    Checks if all positions are filled (no digits left).
    Returns True if board is full (tie condition).
    """
    return all(not spot.isdigit() for spot in board)


# ---------------- Main Game Function ----------------
def tic_tac_toe():
    """
    Main function to run the Tic-Tac-Toe game loop.
    Handles turns, checking win/tie, and replay option.
    """
    print("Welcome to Tic-Tac-Toe!")
    player_name = input(Fore.GREEN + "Enter your name: " + Style.RESET_ALL)

    while True:
        # Initialize the board with numbers 1-9
        board = ['1', '2', '3', '4', '5', '6', '7', '8', '9']
        # Get player and AI symbols
        player_symbol, ai_symbol = player_choice()
        turn = 'Player'
        game_on = True

        # Game loop
        while game_on:
            display_board(board)

            # Player's turn
            if turn == 'Player':
                player_move(board, player_symbol)
                if check_win(board, player_symbol):
                    display_board(board)
                    print("Congratulations! " + player_name + ", you have won the game!")
                    game_on = False
                else:
                    if check_full(board):
                        display_board(board)
                        print("It's a tie!")
                        break
                    else:
                        turn = 'AI'

            # AI's turn
            else:
                ai_move(board, ai_symbol, player_symbol)
                if check_win(board, ai_symbol):
                    display_board(board)
                    print("AI has won the game!")
                    game_on = False
                else:
                    if check_full(board):
                        display_board(board)
                        print("It's a tie!")
                        break
                    else:
                        turn = 'Player'

        # Ask if player wants to play again
        play_again = input("Do you want to play again? (yes/no): ").lower()
        if play_again != 'yes':
            print("Thank you for playing!")
            break


# ---------------- Run the Game ----------------
if __name__ == "__main__":
    tic_tac_toe()
