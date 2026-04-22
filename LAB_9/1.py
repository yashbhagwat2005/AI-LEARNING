import numpy as np

rows = 3
columns = 3
node_count = 0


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

    diagonal = np.diag(board)
    anti_diagonal = np.diag(board[:, ::-1])

    if np.all(diagonal == "X") or np.all(anti_diagonal == "X"):
        return 1
    if np.all(diagonal == "O") or np.all(anti_diagonal == "O"):
        return -1

    if np.all(board != "_"):
        return 0

    return None


def min_move(board, depth=0):
    global node_count
    node_count += 1

    terminal = terminal_state(board)
    if terminal is not None:
        print("  " * depth + f"Leaf (MIN): {terminal}")
        return terminal

    v = 100
    print("  " * depth + "MIN node")

    for i in range(rows):
        for j in range(columns):
            if board[i][j] == "_":
                board[i][j] = "O"

                print("  " * depth + f"O -> ({i},{j})")
                val = max_move(board, depth + 1)

                v = min(v, val)
                board[i][j] = "_"

    print("  " * depth + f"MIN returns {v}")
    return v


def max_move(board, depth=0):
    global node_count
    node_count += 1

    terminal = terminal_state(board)
    if terminal is not None:
        print("  " * depth + f"Leaf (MAX): {terminal}")
        return terminal

    v = -100
    print("  " * depth + "MAX node")

    for i in range(rows):
        for j in range(columns):
            if board[i][j] == "_":
                board[i][j] = "X"

                print("  " * depth + f"X -> ({i},{j})")
                val = min_move(board, depth + 1)

                v = max(v, val)
                board[i][j] = "_"

    print("  " * depth + f"MAX returns {v}")
    return v


def minimax_decision(board):
    best_value = -100
    best_move = (-1, -1)

    for i in range(rows):
        for j in range(columns):
            if board[i][j] == "_":
                board[i][j] = "X"
                move_value = min_move(board)
                board[i][j] = "_"

                if move_value > best_value:
                    best_value = move_value
                    best_move = (i, j)

    return best_move


def main():
    global node_count

    tic_toe = [
        ["O","X","O"],
        ["X","X","_"],
        ["O","_","_"],
    ]
    board = np.array(tic_toe)
    

    best_move = minimax_decision(board)

    print("Best Move for X:", best_move)

    print("\n--- TREE VISUALIZATION ---\n")
    node_count = 0

    max_move(board)

    print("\nTotal nodes explored:", node_count)
    print("Best Move for X:", best_move)
    print("Initial Board:")
    print_board(board)



if __name__ == "__main__":
    main()