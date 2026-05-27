import math

PLAYER_X = 'X'
PLAYER_O = 'O'
EMPTY = '_'

board = [
    [EMPTY, EMPTY, EMPTY],
    [EMPTY, EMPTY, EMPTY],
    [EMPTY, EMPTY, EMPTY]
]


def print_board(board):
    for row in board:
        print(" ".join(row))
    print()


def is_moves_left(board):
    for row in board:
        if EMPTY in row:
            return True
    return False


def evaluate(board):

    # Rows
    for row in board:
        if row[0] == row[1] == row[2] and row[0] != EMPTY:
            if row[0] == PLAYER_X:
                return 10
            else:
                return -10

    # Columns
    for col in range(3):
        if board[0][col] == board[1][col] == board[2][col] and board[0][col] != EMPTY:
            if board[0][col] == PLAYER_X:
                return 10
            else:
                return -10

    # Diagonals
    if board[0][0] == board[1][1] == board[2][2] and board[0][0] != EMPTY:
        if board[0][0] == PLAYER_X:
            return 10
        else:
            return -10

    if board[0][2] == board[1][1] == board[2][0] and board[0][2] != EMPTY:
        if board[0][2] == PLAYER_X:
            return 10
        else:
            return -10

    return 0


def minimax(board, depth, is_max):

    score = evaluate(board)

    if score == 10:
        return score - depth

    if score == -10:
        return score + depth

    if not is_moves_left(board):
        return 0

    if is_max:

        best = -math.inf

        for i in range(3):
            for j in range(3):

                if board[i][j] == EMPTY:

                    board[i][j] = PLAYER_X

                    best = max(
                        best,
                        minimax(board, depth + 1, False)
                    )

                    board[i][j] = EMPTY

        return best

    else:

        best = math.inf

        for i in range(3):
            for j in range(3):

                if board[i][j] == EMPTY:

                    board[i][j] = PLAYER_O

                    best = min(
                        best,
                        minimax(board, depth + 1, True)
                    )

                    board[i][j] = EMPTY

        return best


def best_move(board):

    best_val = -math.inf
    move = (-1, -1)

    for i in range(3):
        for j in range(3):

            if board[i][j] == EMPTY:

                board[i][j] = PLAYER_X

                move_val = minimax(board, 0, False)

                board[i][j] = EMPTY

                if move_val > best_val:
                    move = (i, j)
                    best_val = move_val

    return move


board[0][0] = 'X'
board[0][1] = 'X'
board[1][0] = 'O'
board[1][1] = 'O'

print_board(board)

move = best_move(board)

print("Best Move:", move)
