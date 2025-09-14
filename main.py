from boardclass import board
import random

def render(game_board):
    print("   0 1 2")
    print("   ------")
    print(f"0| {game_board.get(0, 0) or " "} {game_board.get(0, 1) or " "} {game_board.get(0,2) or " "}")
    print(f"1| {game_board.get(1, 0) or " "} {game_board.get(1, 1) or " "} {game_board.get(1, 2) or " "}")
    print(f"2| {game_board.get(2, 0) or " "} {game_board.get(2, 1) or " "} {game_board.get(2,2) or " "}")

def prompt_move(board: board):
    x_coordinate = int(input("What's the X coordinate of your next move?: "))
    y_coordinate = int(input("What's the Y coordinate of your next move?: "))

    successful = board.make_move(x_coordinate, y_coordinate, 'X')

    if not successful:
        print("That spot is occupied! Please try again.")
        prompt_move(board)

def check_for_same_element(list, element):
    return list[0] == element and list[1] == element and list[2] == element

def check_winner(board: board):
    diagonals = board.get_board_diagonals()
    rows = board.get_board_rows()
    columns = board.get_board_column()

    winner = None

    for column in columns:
        if check_for_same_element(column, 'X'):
            return 'X'
        elif check_for_same_element(column, 'O'):
            return 'O'
    
    for diagonal in diagonals:
        if check_for_same_element(diagonal, 'X'):
            return 'X'
        elif check_for_same_element(diagonal, 'O'):
            return 'O'
    
    for row in rows:
        if check_for_same_element(row, 'X'):
            return 'X'
        elif check_for_same_element(row, 'O'):
            return 'O'
    
    return None

def make_move(board: board):
    x = random.randint(0, 2)
    y = random.randint(0, 2)

    successful = board.make_move(x, y, 'O')

    if not successful:
        make_move(board)

def check_board(board: board):
    if board.is_board_full():
        print("The board is full!")
        print("It's a draw!")
        return True
    return False

def initiate_game():
    game_board = board()
    print("Welcome!")
    print("This is the current board: ")
    print("You are: X")
    render(game_board)

    while True:
        if game_board.full:
            print("The board is full!")
            print("It's a draw!")
            break

        prompt_move(game_board)
        make_move(game_board)

        render(game_board)

        winner = check_winner(game_board)
        if winner is not None:
            print("The winner is %s!" % (winner))
            break

initiate_game()


