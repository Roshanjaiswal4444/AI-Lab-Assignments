# Tower of Hanoi using recursion

def hanoi(disks, source, auxiliary, destination):
    if disks == 1:
        print("Move disk 1 from", source, "to", destination)
        return

    hanoi(disks - 1, source, destination, auxiliary)
    print("Move disk", disks, "from", source, "to", destination)
    hanoi(disks - 1, auxiliary, source, destination)

n = int(input("Enter number of disks: "))

if n <= 0:
    print("Please enter a positive number.")
else:
    print("Steps:")
    hanoi(n, "A", "B", "C")
    print("Total moves =", 2 ** n - 1)
