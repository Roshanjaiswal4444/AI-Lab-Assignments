# Solve the 8 puzzle using Breadth First Search (BFS)
from collections import deque

initial_state = (1, 2, 3,
                 4, 0, 6,
                 7, 5, 8)

goal_state = (1, 2, 3,
              4, 5, 6,
              7, 8, 0)


def successor(state):
    """Return each valid next board and the blank's move direction."""
    next_states = []
    blank = state.index(0)
    row, col = divmod(blank, 3)

    moves = [(-1, 0, "Up"), (1, 0, "Down"),
             (0, -1, "Left"), (0, 1, "Right")]

    for row_change, col_change, direction in moves:
        new_row = row + row_change
        new_col = col + col_change

        if 0 <= new_row < 3 and 0 <= new_col < 3:
            new_blank = new_row * 3 + new_col
            board = list(state)
            board[blank], board[new_blank] = board[new_blank], board[blank]
            next_states.append((tuple(board), direction))

    return next_states


def breadth_first_search():
    queue = deque([(initial_state, [])])
    visited = {initial_state}

    while queue:
        current, moves_so_far = queue.popleft()

        if current == goal_state:
            return moves_so_far

        for next_board, direction in successor(current):
            if next_board not in visited:
                visited.add(next_board)
                new_path = moves_so_far + [(direction, next_board)]
                queue.append((next_board, new_path))

    return None


def display_board(state):
    for start in range(0, 9, 3):
        print(state[start:start + 3])


solution = breadth_first_search()
print("8 PUZZLE PROBLEM")
print("=" * 40)
print("Initial State:")
display_board(initial_state)

if solution is None:
    print("No solution found.")
else:
    for step, (direction, board) in enumerate(solution, 1):
        print("\nStep", step, "- Blank moves", direction)
        display_board(board)

    print("\nTotal moves:", len(solution))
    print("Goal reached successfully!")
