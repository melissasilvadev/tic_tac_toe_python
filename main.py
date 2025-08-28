from random import randrange

board = [
    [1, 2, 3],
    [4,"X", 6],
    [7, 8, 9]
]

free_fields =  [ 
    (0,0),
    (0,1),
    (0,2),
    (1,0),
    (1,2),
    (2,0),
    (2,1),
    (2,2)
]

def display_board(board):
    print("+", "+", "+", "+", sep="-------")
    for row in range(3): 
        print("|", "|", "|", "|", sep="       ")
        for col in range(3):
            print(f"|   {board[row][col]}   ",sep="|", end="")
        print("|")
        print("|", "|", "|", "|", sep="       ")
        print("+", "+", "+", "+", sep="-------")

def enter_move(board):
    while True:
        valid_move = False

        try:
            user_move = int(input("Enter your move: "))
        except ValueError:
            print("It's not a number")
            continue

        if user_move > 0 and user_move < 10:
            valid_move = True
        else:
            print("Number must be between 1 and 9.")
            continue

        row = (user_move - 1) // 3
        column = (user_move - 1) % 3

        if (row,column) in free_fields:
            board[row][column] = "O"
            break
        else:
            print("This square is already taken.")
            continue

def make_list_of_free_fields(board):
    free_fields.clear()
    for row in range(len(board)):
        for col in range(len(board[0])):
            if board[row][col] != "X" and board[row][col] != "O":
                free_fields.append((row,col))

def victory_for(board, sign):
    winner = f"The winner is {sign}!"
    tie = "Tie!"

    for row in range(len(board)):
        equalSigns = False
        for col in range(len(board[0])):
            if board[row][col] == sign:
                equalSigns = True
            else:
                equalSigns = False
                break
    
        if equalSigns:
            return winner

    for col in range(len(board)):
        equalSigns = False
        for row in range(len(board[0])):
            if board[row][col] == sign:
                equalSigns = True
            else:
                equalSigns = False
                break
        if equalSigns:
            return winner

    if (board[0][0] == sign and board[1][1] == sign and board[2][2] == sign) or (board[0][2] == sign and board[1][1] == sign and board[2][0] == sign):
        return winner
    
    if len(free_fields) == 0:
        return tie
    else:
        return None

def draw_move(board):
    random_index = randrange(len(free_fields))
    position = free_fields[random_index]

    board[position[0]][position[1]] = "X"

display_board(board)
user_turn = True
while True:
    if user_turn:
        enter_move(board)
        user_turn = False
        sign = "O"
    else:
        draw_move(board)
        sign = "X"
        user_turn = True
    make_list_of_free_fields(board)
    display_board(board)
    result = victory_for(board, sign)
    if  result != None:
        print(result)
        break