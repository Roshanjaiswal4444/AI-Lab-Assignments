# Lab 2 - Vacuum Cleaning Agent

## Theory

A vacuum cleaning agent senses whether a room is clean or dirty. It performs the cleaning action only when dirt is present. In this program, the room is represented by a two-dimensional list.

## Working

- The room has 10 rows and 10 columns.
- 0 represents a clean cell and 1 represents a dirty cell.
- The vacuum cleaner starts from a randomly selected cell.
- It checks each of the 100 cells once and cleans a dirty cell.
- Cleaning one dirty cell adds 2 to the total cost.

## Run

Python 3 is required. Run:

    python vacuum_agent.py

The program first prints the room, then reports whether each cell needed cleaning. Since the room and starting cell are random, the total cost can change on each run. The final matrix should contain only 0 values, and the last line should report True.
