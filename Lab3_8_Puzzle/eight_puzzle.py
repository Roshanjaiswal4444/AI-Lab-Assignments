# 8 Puzzle problem using Breadth First Search
from collections import deque

initial = (1, 2, 3,
           4, 0, 6,
           7, 5, 8)

goal = (1, 2, 3,
        4, 5, 6,
        7, 8, 0)

def successor(state):
    result = []
    pos = state.index(0)
    row, col = divmod(pos, 3)

    moves = [(-1, 0, "Up"), (1, 0, "Down"),
             (0, -1, "Left"), (0, 1, "Right")]

    for dr, dc, action in moves:
        r, c = row + dr, col + dc
        if 0 <= r < 3 and 0 <= c < 3:
            new_pos = r * 3 + c
            new_state = list(state)
            new_state[pos], new_state[new_pos] = (
                new_state[new_pos], new_state[pos])
            result.append((tuple(new_state), action))

    return result

def bfs_search():
    queue = deque([(initial, [])])
    visited = {initial}

    while queue:
        state, path = queue.popleft()

        if state == goal:
            return path

        for new_state, action in successor(state):
            if new_state not in visited:
                visited.add(new_state)
                queue.append((new_state, path + [(action, new_state)]))

    return None

def display(state):
    for i in range(0, 9, 3):
        print(state[i:i + 3])

solution = bfs_search()

print("8 PUZZLE PROBLEM")
print("=" * 40)
print("Initial State:")
display(initial)

if solution is not None:
    for step, (action, state) in enumerate(solution, 1):
        print("\nStep:", step, "| Move:", action)
        display(state)

    print("\nTotal moves:", len(solution))
    print("Goal reached successfully!")
else:
    print("No solution found.")
