from random import randrange


def display_board(board):
    # prints the board the way the example shows it
    line = "+-------+-------+-------+"
    empty = "|       |       |       |"
    print(line)
    for row in range(3):
        print(empty)
        print("|   " + str(board[row][0]) + "   |   " + str(board[row][1]) + "   |   " + str(board[row][2]) + "   |")
        print(empty)
        print(line)


def enter_move(board):
    # asks the player (us) for a square number until a valid one is given
    while True:
        move = input("Enter your move: ")

        if not move.isdigit():
            print("Please type a number between 1 and 9!")
            continue

        move = int(move)
        if move < 1 or move > 9:
            print("The number must be from 1 to 9!")
            continue

        row = (move - 1) // 3
        col = (move - 1) % 3

        if board[row][col] == "X" or board[row][col] == "O":
            print("That square is already taken!")
            continue

        board[row][col] = "O"
        break


def make_list_of_free_fields(board):
    # returns a list of (row, col) tuples for squares that are still free
    free = []
    for row in range(3):
        for col in range(3):
            if board[row][col] != "X" and board[row][col] != "O":
                free.append((row, col))
    return free


def victory_for(board, sign):
    # checking the three rows and the three columns
    for i in range(3):
        if board[i][0] == sign and board[i][1] == sign and board[i][2] == sign:
            return True
        if board[0][i] == sign and board[1][i] == sign and board[2][i] == sign:
            return True

    # check both diagonals
    if board[0][0] == sign and board[1][1] == sign and board[2][2] == sign:
        return True
    if board[0][2] == sign and board[1][1] == sign and board[2][0] == sign:
        return True

    return False


def draw_move(board):
    # the computer picks a random free square and puts an X there
    free = make_list_of_free_fields(board)
    choice = randrange(len(free))
    row, col = free[choice]
    board[row][col] = "X"


def check_game_over(board):
    # returns True (and prints the result) if the game has ended
    if victory_for(board, "O"):
        print("You won!")
        return True
    if victory_for(board, "X"):
        print("The computer won!")
        return True
    if len(make_list_of_free_fields(board)) == 0:
        print("It's a tie!")
        return True
    return False


#main program
board = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
board[1][1] = "X"  # computer always starts in the middle
display_board(board)

while True:
    enter_move(board)
    display_board(board)
    if check_game_over(board):
        break

    draw_move(board)
    display_board(board)
    if check_game_over(board):
        break
