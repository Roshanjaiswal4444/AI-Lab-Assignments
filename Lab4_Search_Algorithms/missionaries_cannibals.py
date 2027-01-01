# Missionaries and Cannibals problem using BFS

from collections import deque

# State: (missionaries_left, cannibals_left, boat_side)
START = (3, 3, 1)
GOAL = (0, 0, 0)
BOAT_MOVES = [(1, 0), (2, 0), (0, 1), (0, 2), (1, 1)]

def valid(state):
    m, c, boat = state
    if not (0 <= m <= 3 and 0 <= c <= 3):
        return False
    # Cannibals must not outnumber missionaries on either bank.
    if m > 0 and c > m:
        return False
    right_m, right_c = 3 - m, 3 - c
    if right_m > 0 and right_c > right_m:
        return False
    return True

def neighbours(state):
    m, c, boat = state
    result = []

    for move_m, move_c in BOAT_MOVES:
        if boat == 1:
            new_state = (m - move_m, c - move_c, 0)
        else:
            new_state = (m + move_m, c + move_c, 1)

        if valid(new_state):
            result.append(new_state)

    return result

def solve():
    queue = deque([(START, [START])])
    visited = {START}

    while queue:
        state, path = queue.popleft()
        if state == GOAL:
            return path

        for nxt in neighbours(state):
            if nxt not in visited:
                visited.add(nxt)
                queue.append((nxt, path + [nxt]))

    return None

path = solve()
if path:
    for step, state in enumerate(path):
        side = "Left" if state[2] == 1 else "Right"
        print(step, ":", state[0], "M,", state[1], "C on left; boat on", side)
else:
    print("No solution")
