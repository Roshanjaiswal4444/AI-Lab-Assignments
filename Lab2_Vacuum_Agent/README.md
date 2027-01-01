# Lab 2 - Vacuum Cleaning Agent

## Theory

A vacuum cleaning agent checks the condition of a room and cleans a place whenever dirt is found.

## Working

- The room is represented by a 10 x 10 matrix.
- 0 represents a clean cell and 1 represents a dirty cell.
- The vacuum cleaner starts from a randomly selected position.
- It checks each cell and cleans it if it is dirty.
- Cleaning one dirty cell costs 2.
- After checking all 100 cells, the program displays the final room condition and total cleaning cost.

## Run

Use Python 3:

```bash
python vacuum_agent.py
```

The initial room and starting position are random, so the output and total cost can be different each time. After the program finishes, all cells should contain 0.
