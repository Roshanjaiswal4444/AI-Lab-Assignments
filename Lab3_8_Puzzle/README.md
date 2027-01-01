# Lab 3 - 8 Puzzle

## Theory

The 8 puzzle has eight numbered tiles and one blank space arranged in a 3 x 3 board. A move slides one tile into the blank space. The aim is to change the initial arrangement into the goal arrangement.

## Working

The blank space is stored as 0. The successor function generates the legal moves (Up, Down, Left and Right). Breadth First Search (BFS) checks the states level by level using a queue. Since every move has the same cost, BFS finds a solution with the minimum number of moves.

## Run

    python eight_puzzle.py

The program displays the starting board, each move and board, and the total number of moves. With the states currently in the file, the blank moves Down and then Right, so the goal is reached in two moves.
