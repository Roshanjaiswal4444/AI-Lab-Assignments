# Water Jug problem using BFS
from collections import deque

# Jug A has capacity 4 litres and Jug B has capacity 3 litres.
start = (0, 0)
goal = 2

def successor(state):
    a, b = state
    pour_a_b = min(a, 3 - b)
    pour_b_a = min(b, 4 - a)

    states = [
        ((4, b), "Fill 4L jug"),
        ((a, 3), "Fill 3L jug"),
        ((0, b), "Empty 4L jug"),
        ((a, 0), "Empty 3L jug"),
        ((a - pour_a_b, b + pour_a_b), "Pour 4L jug into 3L jug"),
        ((a + pour_b_a, b - pour_b_a), "Pour 3L jug into 4L jug")
    ]
    return [(new_state, action) for new_state, action in states
            if new_state != state]

def bfs():
    queue = deque([(start, [])])
    visited = {start}

    while queue:
        state, path = queue.popleft()
        if state[0] == goal:
            return path

        for new_state, action in successor(state):
            a, b = new_state
            if 0 <= a <= 4 and 0 <= b <= 3 and new_state not in visited:
                visited.add(new_state)
                queue.append((new_state, path + [(action, new_state)]))

    return None

solution = bfs()

print("WATER JUG PROBLEM")
print("=" * 65)
print(f"{'Step':<8}{'4L Jug':<15}{'3L Jug':<15}{'Action'}")
print("-" * 65)
print(f"{0:<8}{0:<15}{0:<15}Initial State")

if solution is not None:
    for i, (action, state) in enumerate(solution, 1):
        print(f"{i:<8}{state[0]:<15}{state[1]:<15}{action}")
    print("-" * 65)
    print("Total moves:", len(solution))
    print("Goal reached successfully!")
else:
    print("No solution found.")
