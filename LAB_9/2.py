import numpy as np

rows = 3
columns = 3


def print_board(board):
    for row in board:
        print(" ".join(row))
    print()


def terminal_state(board):
    for i in range(rows):
        row = board[i, :]
        col = board[:, i]

        if np.all(row == "X") or np.all(col == "X"):
            return 1
        if np.all(row == "O") or np.all(col == "O"):
            return -1

    if np.all(np.diag(board) == "X") or np.all(np.diag(board[:, ::-1]) == "X"):
        return 1
    if np.all(np.diag(board) == "O") or np.all(np.diag(board[:, ::-1]) == "O"):
        return -1

    if np.all(board != "_"):
        return 0

    return None


def max_value(board, alpha, beta):
    terminal = terminal_state(board)
    if terminal is not None:
        return terminal

    v = -100

    for i in range(rows):
        for j in range(columns):
            if board[i][j] == "_":
                board[i][j] = "X"

                v = max(v, min_value(board, alpha, beta))

                board[i][j] = "_"

                # 🔥 PRUNING CONDITION
                if v >= beta:
                    return v

                alpha = max(alpha, v)

    return v


def min_value(board, alpha, beta):
    terminal = terminal_state(board)
    if terminal is not None:
        return terminal

    v = 100

    for i in range(rows):
        for j in range(columns):
            if board[i][j] == "_":
                board[i][j] = "O"

                v = min(v, max_value(board, alpha, beta))

                board[i][j] = "_"

                if v <= alpha:
                    return v

                beta = min(beta, v)

    return v


def alpha_beta_decision(board):
    best_value = -100
    best_move = (-1, -1)

    alpha = -100
    beta = 100

    for i in range(rows):
        for j in range(columns):
            if board[i][j] == "_":
                board[i][j] = "X"

                move_value = min_value(board, alpha, beta)

                board[i][j] = "_"

                if move_value > best_value:
                    best_value = move_value
                    best_move = (i, j)

                alpha = max(alpha, best_value)

    return best_move


def main():
    board = np.full((3, 3), "_")
    
    print("Initial Board:")
    print_board(board)

    move = alpha_beta_decision(board)

    print("Best Move:", move)


if __name__ == "__main__":
    main()