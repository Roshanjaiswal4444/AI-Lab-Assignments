# Simple vacuum cleaning agent using a small room model

rooms = {
    "A": "Dirty",
    "B": "Dirty",
    "C": "Clean",
    "D": "Dirty"
}

def show_rooms():
    print("\nRoom status:")
    for room, status in rooms.items():
        print(room, ":", status)

def vacuum_agent():
    print("Vacuum Cleaning Agent")
    show_rooms()

    for room in rooms:
        if rooms[room] == "Dirty":
            print("\nMoving to room", room)
            print("Room is dirty. Cleaning...")
            rooms[room] = "Clean"
        else:
            print("\nRoom", room, "is already clean.")

    print("\nCleaning completed.")
    show_rooms()

vacuum_agent()
