# ============================================================
# MINIMAX ALGORITHM - TIC TAC TOE
# Artificial Intelligence Lab
# ============================================================


# ------------------------------------------------------------
# Create an empty board
# Board positions:
#
# 0 | 1 | 2
# ---------
# 3 | 4 | 5
# ---------
# 6 | 7 | 8
# ------------------------------------------------------------

def create_board():

    # Create list of 9 empty spaces
    return [' '] * 9


# ------------------------------------------------------------
# Display board on screen
# ------------------------------------------------------------

def print_board(board):

    print(f"{board[0]} | {board[1]} | {board[2]}")
    print("---------")

    print(f"{board[3]} | {board[4]} | {board[5]}")
    print("---------")

    print(f"{board[6]} | {board[7]} | {board[8]}")


# ------------------------------------------------------------
# Find empty cells
# These are legal moves
# ------------------------------------------------------------

def get_empty_cells(board):

    empty = []

    # Check all positions
    for i in range(9):

        # If cell empty, save index
        if board[i] == ' ':
            empty.append(i)

    return empty


# ------------------------------------------------------------
# All winning combinations
# ------------------------------------------------------------

WIN_COMBOS = [

    (0,1,2),
    (3,4,5),
    (6,7,8),

    (0,3,6),
    (1,4,7),
    (2,5,8),

    (0,4,8),
    (2,4,6)

]


# ------------------------------------------------------------
# Check if player wins
# ------------------------------------------------------------

def check_winner(board, player):

    # Check every winning pattern
    for a,b,c in WIN_COMBOS:

        # If all three positions contain player's symbol
        if board[a] == player and board[b] == player and board[c] == player:

            return True

    return False


# ------------------------------------------------------------
# Check if game ends
# ------------------------------------------------------------

def is_terminal(board):

    # AI wins
    if check_winner(board,'O'):
        return True

    # Human wins
    if check_winner(board,'X'):
        return True

    # Draw
    if len(get_empty_cells(board)) == 0:
        return True

    return False


# ------------------------------------------------------------
# Utility function
#
# +10 = AI wins
# -10 = Human wins
# 0 = Draw
# ------------------------------------------------------------

def utility(board):

    if check_winner(board,'O'):

        return 10

    elif check_winner(board,'X'):

        return -10

    else:

        return 0


# ============================================================
# MINIMAX ALGORITHM
# ============================================================

def minimax(board, depth, is_maximizing):

    # Base case:
    # Stop recursion if game ends

    if is_terminal(board):

        return utility(board)


    # --------------------------------------------------------
    # MAX PLAYER (AI)
    # --------------------------------------------------------

    if is_maximizing:

        # Initialize with lowest value
        best_score = float('-inf')

        # Try every possible move
        for cell in get_empty_cells(board):

            # Make move
            board[cell] = 'O'

            # Recursive call
            score = minimax(board, depth+1, False)

            # Undo move (backtracking)
            board[cell] = ' '

            # Keep larger score
            best_score = max(best_score, score)

        return best_score


    # --------------------------------------------------------
    # MIN PLAYER (Human)
    # --------------------------------------------------------

    else:

        # Initialize with highest value
        best_score = float('inf')

        # Try every move
        for cell in get_empty_cells(board):

            # Make move
            board[cell] = 'X'

            # Recursive call
            score = minimax(board, depth+1, True)

            # Undo move
            board[cell] = ' '

            # Keep smaller score
            best_score = min(best_score, score)

        return best_score


# ============================================================
# Find best move for AI
# ============================================================

def find_best_move(board):

    best_score = float('-inf')

    best_move = None


    # Try all possible moves
    for cell in get_empty_cells(board):

        # Place AI move
        board[cell] = 'O'

        # Evaluate move using minimax
        score = minimax(board,0,False)

        # Undo move
        board[cell] = ' '

        print(f"Trying cell {cell}: Score = {score}")

        # Update best move
        if score > best_score:

            best_score = score
            best_move = cell


    print(f"AI chooses position {best_move}")

    return best_move


# ============================================================
# Main game loop
# ============================================================

def play_game():

    # Create board
    board = create_board()

    print("Tic Tac Toe with Minimax")
    print("You are X")
    print("AI is O")

    print_board(board)


    # Continue until game ends
    while not is_terminal(board):


        # --------------------
        # Human turn
        # --------------------

        valid = False

        while not valid:

            try:

                move = int(input("\nEnter move (0-8): "))

                # Check empty cell
                if board[move] == ' ':

                    board[move] = 'X'

                    valid = True

                else:

                    print("Cell already occupied")

            except:

                print("Invalid input")


        print_board(board)


        # Stop if game ends
        if is_terminal(board):

            break


        # --------------------
        # AI turn
        # --------------------

        print("\nAI thinking...")

        ai_move = find_best_move(board)

        board[ai_move] = 'O'

        print(f"AI played: {ai_move}")

        print_board(board)


    # ====================================================
    # Display result
    # ====================================================

    if check_winner(board,'O'):

        print("\nAI wins")

    elif check_winner(board,'X'):

        print("\nYou win")

    else:

        print("\nGame Draw")


# ============================================================
# Program starts here
# ============================================================

if __name__ == "__main__":

    play_game()