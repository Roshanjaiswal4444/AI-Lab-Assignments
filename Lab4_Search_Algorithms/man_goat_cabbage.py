# Farmer, wolf, goat and cabbage river crossing using BFS
from collections import deque

# State order: (farmer, wolf, goat, cabbage); 0 = left, 1 = right
START = (0, 0, 0, 0)
GOAL = (1, 1, 1, 1)
ITEMS = [None, 1, 2, 3]  # Farmer may cross alone or take one item.


def safe(state):
    farmer, wolf, goat, cabbage = state

    if wolf == goat and farmer != wolf:
        return False
    if goat == cabbage and farmer != goat:
        return False
    return True


def successor(state):
    farmer = state[0]
    other_bank = 1 - farmer
    next_states = []

    for item in ITEMS:
        new_state = list(state)
        new_state[0] = other_bank

        if item is not None:
            if state[item] != farmer:
                continue
            new_state[item] = other_bank

        new_state = tuple(new_state)
        if safe(new_state):
            if item is None:
                action = "Farmer crosses alone"
            else:
                names = {1: "wolf", 2: "goat", 3: "cabbage"}
                action = "Farmer takes the " + names[item]
            next_states.append((new_state, action))

    return next_states


def breadth_first_search():
    queue = deque([(START, [])])
    visited = {START}

    while queue:
        state, moves = queue.popleft()
        if state == GOAL:
            return moves

        for next_state, action in successor(state):
            if next_state not in visited:
                visited.add(next_state)
                queue.append((next_state, moves + [(action, next_state)]))

    return None


def side_name(side):
    return "Right" if side == 1 else "Left"


solution = breadth_first_search()
print("FARMER, WOLF, GOAT AND CABBAGE")
print("=" * 76)
print("Step 0: All four are on the left bank.")

if solution is None:
    print("No solution found.")
else:
    for step, (action, state) in enumerate(solution, 1):
        farmer, wolf, goat, cabbage = state
        print(f"Step {step}: {action}")
        print("  Farmer:", side_name(farmer),
              "| Wolf:", side_name(wolf),
              "| Goat:", side_name(goat),
              "| Cabbage:", side_name(cabbage))

    print("-" * 76)
    print("Total crossings:", len(solution))
    print("Everyone reached the right bank safely.")
