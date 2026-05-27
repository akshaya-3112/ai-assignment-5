import math

PLAYER_X = 'X'
PLAYER_O = 'O'
EMPTY = '_'

board = [
    [EMPTY, EMPTY, EMPTY],
    [EMPTY, EMPTY, EMPTY],
    [EMPTY, EMPTY, EMPTY]
]


def is_moves_left(board):
    for row in board:
        if EMPTY in row:
            return True
    return False


def evaluate(board):

    for row in board:
        if row[0] == row[1] == row[2] and row[0] != EMPTY:
            return 10 if row[0] == PLAYER_X else -10

    for col in range(3):
        if board[0][col] == board[1][col] == board[2][col] and board[0][col] != EMPTY:
            return 10 if board[0][col] == PLAYER_X else -10

    if board[0][0] == board[1][1] == board[2][2] and board[0][0] != EMPTY:
        return 10 if board[0][0] == PLAYER_X else -10

    if board[0][2] == board[1][1] == board[2][0] and board[0][2] != EMPTY:
        return 10 if board[0][2] == PLAYER_X else -10

    return 0


def alphabeta(board, depth, alpha, beta, is_max):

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
                        alphabeta(board, depth + 1, alpha, beta, False)
                    )

                    board[i][j] = EMPTY

                    alpha = max(alpha, best)

                    if beta <= alpha:
                        break

        return best

    else:

        best = math.inf

        for i in range(3):
            for j in range(3):

                if board[i][j] == EMPTY:

                    board[i][j] = PLAYER_O

                    best = min(
                        best,
                        alphabeta(board, depth + 1, alpha, beta, True)
                    )

                    board[i][j] = EMPTY

                    beta = min(beta, best)

                    if beta <= alpha:
                        break

        return best


board[0][0] = 'X'
board[0][1] = 'X'
board[1][0] = 'O'
board[1][1] = 'O'

result = alphabeta(board, 0, -math.inf, math.inf, True)

print("Optimal Value:", result)
