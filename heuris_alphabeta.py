import math

PLAYER_X = 'X'
PLAYER_O = 'O'
EMPTY = '_'


def heuristic(board):

    score = 0

    if board[1][1] == PLAYER_X:
        score += 3

    for row in board:
        if row.count(PLAYER_X) == 2 and row.count(EMPTY) == 1:
            score += 5

    for row in board:
        if row.count(PLAYER_O) == 2 and row.count(EMPTY) == 1:
            score -= 5

    return score


def evaluate(board):

    for row in board:
        if row[0] == row[1] == row[2] and row[0] != EMPTY:
            return 100 if row[0] == PLAYER_X else -100

    return 0


def moves_left(board):
    for row in board:
        if EMPTY in row:
            return True
    return False


def heuristic_alphabeta(board, depth, alpha, beta, is_max, max_depth):

    score = evaluate(board)

    if score != 0:
        return score

    if depth == max_depth:
        return heuristic(board)

    if not moves_left(board):
        return 0

    if is_max:

        best = -math.inf

        for i in range(3):
            for j in range(3):

                if board[i][j] == EMPTY:

                    board[i][j] = PLAYER_X

                    best = max(
                        best,
                        heuristic_alphabeta(
                            board,
                            depth + 1,
                            alpha,
                            beta,
                            False,
                            max_depth
                        )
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
                        heuristic_alphabeta(
                            board,
                            depth + 1,
                            alpha,
                            beta,
                            True,
                            max_depth
                        )
                    )

                    board[i][j] = EMPTY

                    beta = min(beta, best)

                    if beta <= alpha:
                        break

        return best


board = [
    ['X', 'O', '_'],
    ['_', 'X', '_'],
    ['O', '_', '_']
]

value = heuristic_alphabeta(
    board,
    0,
    -math.inf,
    math.inf,
    True,
    3
)

print("Heuristic Value:", value)
