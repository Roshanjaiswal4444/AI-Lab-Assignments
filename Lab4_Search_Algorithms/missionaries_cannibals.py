# Missionaries and Cannibals problem using Breadth First Search
from collections import deque

START = (3, 3, 0)       # (missionaries left, cannibals left, boat side)
GOAL = (0, 0, 1)        # boat side 0 = left, 1 = right
BOAT_LOADS = [(1, 0), (2, 0), (0, 1), (0, 2), (1, 1)]


def valid_state(state):
    missionaries_left, cannibals_left, boat = state

    if not (0 <= missionaries_left <= 3 and
            0 <= cannibals_left <= 3 and boat in (0, 1)):
        return False

    missionaries_right = 3 - missionaries_left
    cannibals_right = 3 - cannibals_left

    if missionaries_left > 0 and cannibals_left > missionaries_left:
        return False
    if missionaries_right > 0 and cannibals_right > missionaries_right:
        return False

    return True


def successor(state):
    missionaries, cannibals, boat = state
    next_states = []

    for move_m, move_c in BOAT_LOADS:
        if boat == 0:
            new_state = (missionaries - move_m,
                         cannibals - move_c, 1)
        else:
            new_state = (missionaries + move_m,
                         cannibals + move_c, 0)

        if valid_state(new_state):
            next_states.append(new_state)

    return next_states


def breadth_first_search():
    queue = deque([(START, [START])])
    visited = {START}

    while queue:
        state, path = queue.popleft()
        if state == GOAL:
            return path

        for next_state in successor(state):
            if next_state not in visited:
                visited.add(next_state)
                queue.append((next_state, path + [next_state]))

    return None


solution = breadth_first_search()
print("MISSIONARIES AND CANNIBALS")
print("=" * 63)
print(f"{'Step':<7}{'Left Bank':<19}{'Right Bank':<19}Boat")
print("-" * 63)

if solution is None:
    print("No solution found.")
else:
    for step, (m_left, c_left, boat) in enumerate(solution):
        m_right = 3 - m_left
        c_right = 3 - c_left
        boat_position = "Left" if boat == 0 else "Right"
        left_text = f"M={m_left}, C={c_left}"
        right_text = f"M={m_right}, C={c_right}"
        print(f"{step:<7}{left_text:<19}{right_text:<19}{boat_position}")

    print("-" * 63)
    print("Total crossings:", len(solution) - 1)
    print("All six people crossed safely.")
