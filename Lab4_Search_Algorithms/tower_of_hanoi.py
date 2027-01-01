# Tower of Hanoi with three disks

def move_disks(number, source, helper, destination, moves):
    if number == 1:
        moves.append((1, source, destination))
        return

    move_disks(number - 1, source, destination, helper, moves)
    moves.append((number, source, destination))
    move_disks(number - 1, helper, source, destination, moves)


number_of_disks = 3
steps = []
move_disks(number_of_disks, "A", "B", "C", steps)

print("TOWER OF HANOI")
print("=" * 48)
print("Number of disks:", number_of_disks)
print("\nInitial rods:")
print("A: [3, 2, 1]   B: []   C: []")

print("\nMoves:")
for disk, source, destination in steps:
    print("Move disk", disk, "from", source, "to", destination)

print("\nTotal moves:", len(steps))
print("Final rods:")
print("A: []   B: []   C: [3, 2, 1]")
