# Farmer, wolf, goat and cabbage river crossing

from collections import deque

# F = farmer, W = wolf, G = goat, C = cabbage
START = ("L", "L", "L", "L")
GOAL = ("R", "R", "R", "R")

def safe(state):
    farmer, wolf, goat, cabbage = state

    # Goat cannot stay alone with wolf or cabbage.
    if wolf == goat and farmer != goat:
        return False
    if goat == cabbage and farmer != goat:
        return False
    return True

def neighbours(state):
    farmer, wolf, goat, cabbage = state
    other = "R" if farmer == "L" else "L"
    result = []

    # Farmer can cross alone or take one item with him.
    for item in range(4):
        new_state = list(state)
        new_state[0] = other

        if item != 0:
            if state[item] != farmer:
                continue
            new_state[item] = other

        new_state = tuple(new_state)
        if safe(new_state):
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

answer = solve()
if answer:
    for i, state in enumerate(answer):
        print(i, state)
else:
    print("No solution")
