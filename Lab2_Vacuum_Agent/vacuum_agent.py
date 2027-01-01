# Vacuum cleaning agent
import random

rows = 10
cols = 10

# 0 means clean and 1 means dirty
room = [[random.randint(0, 1) for _ in range(cols)]
        for _ in range(rows)]

# Starting position of the vacuum cleaner
start_row = random.randint(0, rows - 1)
start_col = random.randint(0, cols - 1)

print("Initial Room Condition:")
for row in room:
    print(row)

print("\nVacuum cleaner starts at:", (start_row, start_col))

cost = 0

# Visit every cell once, starting from the selected position.
start_index = start_row * cols + start_col

for step in range(rows * cols):
    index = (start_index + step) % (rows * cols)
    r = index // cols
    c = index % cols

    if room[r][c] == 1:
        print("Cleaning room:", (r, c))
        room[r][c] = 0
        cost += 2
    else:
        print("Room already clean:", (r, c))

print("\nFinal Room Condition:")
for row in room:
    print(row)

print("\nTotal Cleaning Cost:", cost)
print("All rooms are clean!")
