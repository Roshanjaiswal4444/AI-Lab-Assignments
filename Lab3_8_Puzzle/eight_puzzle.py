# 8 puzzle solver using Breadth First Search

from collections import deque

start = (1, 2, 3,
         4, 0, 6,
         7, 5, 8)

goal = (1, 2, 3,
        4, 5, 6,
        7, 8, 0)

def get_neighbours(state):
    zero = state.index(0)
    row, col = divmod(zero, 3)
    moves = []

    # Possible positions of the blank tile
    positions = [(row - 1, col), (row + 1, col),
                 (row, col - 1), (row, col + 1)]

    for r, c in positions:
        if 0 <= r < 3 and 0 <= c < 3:
            new_pos = r * 3 + c
            board = list(state)
            board[zero], board[new_pos] = board[new_pos], board[zero]
            moves.append(tuple(board))

    return moves

def solve_puzzle():
    queue = deque([(start, [start])])
    visited = {start}

    while queue:
        state, path = queue.popleft()

        if state == goal:
            return path

        for next_state in get_neighbours(state):
            if next_state not in visited:
                visited.add(next_state)
                queue.append((next_state, path + [next_state]))

    return None

def display(state):
    for i in range(0, 9, 3):
        print(state[i:i + 3])
    print()

solution = solve_puzzle()

if solution:
    print("Solution found in", len(solution) - 1, "moves")
    for step in solution:
        display(step)
else:
    print("No solution found")
