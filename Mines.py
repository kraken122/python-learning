import random
import sys

rows = int(input("Введите количество строк: "))
cols = int(input("Введите количество столбцов: "))
def create_board(rows , cols):
    game_field = [["." for _ in range(cols)]  for _ in range(rows)]
    return game_field

def print_board(board):
    for row in board:
        print ((" ").join(row))

def place_mines(board, count):
    count_mines = 0
    if count > len(board) * len(board[0]):
        print("Слишком много мин для вашего поля")
        sys.exit()
    while count_mines < count:
        i = random.randint(0, len(board) - 1)
        k = random.randint(0, len(board[0]) - 1)
        if board[i][k] == ".":
            board[i][k] = "*"
            count_mines += 1
        else: pass
    return board

def count_neighbours(board, r, c):
    mines_near = 0
    for dr in (-1, 0 , 1):
        for dc in (-1, 0, 1):
            if dr == 0 and dc == 0:
                continue
            if board[r + dr][c + dc] == "*":
                mines_near += 1
    return mines_near

board = create_board( rows , cols)
board_with_mines = place_mines(board, 26)
print_board(board_with_mines)