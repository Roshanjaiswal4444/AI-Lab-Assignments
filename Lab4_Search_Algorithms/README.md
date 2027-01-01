# Lab 4 - Search and Problem Solving

The programs in this folder solve four small problems. The first three use Breadth First Search (BFS), while Tower of Hanoi uses recursion.

## 1. Water Jug Problem

There are two jugs with capacities of 4 litres and 3 litres. The aim is to measure exactly 2 litres in the 4-litre jug. The program considers filling, emptying and pouring actions, then uses BFS to find a sequence of states.

## 2. Missionaries and Cannibals

Three missionaries and three cannibals have to cross a river in a boat that carries one or two people. A state is accepted only when missionaries are not outnumbered on either bank where missionaries are present.

## 3. Farmer, Wolf, Goat and Cabbage

The farmer must take the wolf, goat and cabbage to the other side. The wolf cannot be left alone with the goat, and the goat cannot be left alone with the cabbage. The program checks these conditions before accepting a move.

## 4. Tower of Hanoi

Three disks are moved from rod A to rod C using rod B. The recursive function moves the smaller stack first, then moves the largest disk, and finally moves the smaller stack onto it.

For the current values, the programs find a 6-move solution for Water Jug, an 11-crossing solution for Missionaries and Cannibals, a 7-crossing solution for the farmer problem, and 7 moves for Tower of Hanoi.

## Run

Run each program separately with Python 3:

    python water_jug.py
    python missionaries_cannibals.py
    python man_goat_cabbage.py
    python tower_of_hanoi.py
