# Water jug problem using Breadth First Search

from collections import deque

JUG_A = 4
JUG_B = 3
TARGET = 2

def next_states(a, b):
    states = [
        (JUG_A, b),                 # Fill jug A
        (a, JUG_B),                 # Fill jug B
        (0, b),                     # Empty jug A
        (a, 0),                     # Empty jug B
        (a - min(a, JUG_B - b), b + min(a, JUG_B - b)),  # A to B
        (a + min(b, JUG_A - a), b - min(b, JUG_A - a))   # B to A
    ]
    return states

def solve():
    queue = deque([((0, 0), [(0, 0)])])
    visited = {(0, 0)}

    while queue:
        (a, b), path = queue.popleft()

        if a == TARGET or b == TARGET:
            return path

        for state in next_states(a, b):
            if state not in visited:
                visited.add(state)
                queue.append((state, path + [state]))

    return None

answer = solve()
if answer:
    print("Steps to get", TARGET, "litres:")
    for step in answer:
        print("Jug A =", step[0], "Jug B =", step[1])
else:
    print("Target cannot be measured")
