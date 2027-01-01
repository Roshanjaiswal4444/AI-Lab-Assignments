# Tower of Hanoi using recursion

def tower_of_hanoi(n, source, auxiliary, destination):
    if n == 1:
        print("Move disk 1 from", source, "to", destination)
        return

    tower_of_hanoi(n - 1, source, destination, auxiliary)
    print("Move disk", n, "from", source, "to", destination)
    tower_of_hanoi(n - 1, auxiliary, source, destination)

n = 3

print("TOWER OF HANOI PROBLEM")
print("=" * 50)
print("Number of disks:", n)
print("\nInitial State:")
print("A: [3, 2, 1]    B: []    C: []")

print("\nSteps to solve:")
tower_of_hanoi(n, "A", "B", "C")

print("\nTotal number of moves:", 2 ** n - 1)
print("\nFinal State:")
print("A: []    B: []    C: [3, 2, 1]")
print("Goal reached successfully!")
