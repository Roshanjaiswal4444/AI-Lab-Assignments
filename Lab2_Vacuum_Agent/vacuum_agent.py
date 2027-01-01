# Vacuum cleaning agent for a 10 x 10 room
import random

ROWS = 10
COLS = 10
CLEAN = 0
DIRTY = 1

# Create the room. 0 means clean and 1 means dirty.
room = [[random.randint(0, 1) for _ in range(COLS)]
        for _ in range(ROWS)]

# Select a random starting cell for the vacuum cleaner.
row = random.randint(0, ROWS - 1)
col = random.randint(0, COLS - 1)
start = (row, col)

print("Initial Room Condition:")
for line in room:
    print(line)

print("\nStarting position:", start)
cleaning_cost = 0

# Visit all cells once. After the last column, move to the next row.
for _ in range(ROWS * COLS):
    if room[row][col] == DIRTY:
        print("Cleaning room:", (row, col))
        room[row][col] = CLEAN
        cleaning_cost += 2
    else:
        print("Room already clean:", (row, col))

    col += 1
    if col == COLS:
        col = 0
        row += 1
        if row == ROWS:
            row = 0

print("\nFinal Room Condition:")
for line in room:
    print(line)

print("\nTotal Cleaning Cost:", cleaning_cost)
print("All rooms are clean:", all(cell == CLEAN for line in room for cell in line))
