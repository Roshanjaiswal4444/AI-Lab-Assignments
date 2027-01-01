# Water Jug problem: measure 2 litres in the 4-litre jug
from collections import deque

CAPACITY_A = 4
CAPACITY_B = 3
TARGET = 2
START = (0, 0)


def successor(state):
    a, b = state
    pour_a_to_b = min(a, CAPACITY_B - b)
    pour_b_to_a = min(b, CAPACITY_A - a)

    possible = [
        ((CAPACITY_A, b), "Fill the 4-litre jug"),
        ((a, CAPACITY_B), "Fill the 3-litre jug"),
        ((0, b), "Empty the 4-litre jug"),
        ((a, 0), "Empty the 3-litre jug"),
        ((a - pour_a_to_b, b + pour_a_to_b), "Pour 4L into 3L"),
        ((a + pour_b_to_a, b - pour_b_to_a), "Pour 3L into 4L")
    ]

    return [(new_state, action) for new_state, action in possible
            if new_state != state]


def breadth_first_search():
    queue = deque([(START, [])])
    visited = {START}

    while queue:
        state, steps = queue.popleft()
        a, b = state

        # The required amount must be in the 4-litre jug.
        if a == TARGET:
            return steps

        for next_state, action in successor(state):
            next_a, next_b = next_state
            inside_limits = (0 <= next_a <= CAPACITY_A and
                             0 <= next_b <= CAPACITY_B)

            if inside_limits and next_state not in visited:
                visited.add(next_state)
                queue.append((next_state, steps + [(action, next_state)]))

    return None


solution = breadth_first_search()
print("WATER JUG PROBLEM")
print("=" * 67)
print(f"{'Step':<8}{'4L Jug':<14}{'3L Jug':<14}Action")
print("-" * 67)
print(f"{0:<8}{0:<14}{0:<14}Initial state")

if solution is None:
    print("No solution found.")
else:
    for number, (action, state) in enumerate(solution, 1):
        print(f"{number:<8}{state[0]:<14}{state[1]:<14}{action}")

    print("-" * 67)
    print("Total moves:", len(solution))
    print("2 litres are in the 4-litre jug.")
