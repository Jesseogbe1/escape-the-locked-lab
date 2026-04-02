class Room:
    def __init__(self, name, description):
        self.name = name
        self.description = description
        self.connections = {}
        self.items = []

    def connect(self, direction, room):
        self.connections[direction] = room

    def describe(self):
        print(f"\nYou are in the {self.name}.")
        print(self.description)

        if self.items:
            print("You see:", ", ".join(self.items))

        print("Exits:", ", ".join(self.connections.keys()))


class Player:
    def __init__(self, start_room):
        self.current_room = start_room
        self.inventory = []

    def move(self, direction):
        if direction in self.current_room.connections:
            self.current_room = self.current_room.connections[direction]
            self.current_room.describe()
        else:
            print("You can't go that way.")

    def take_item(self, item):
        if item in self.current_room.items:
            self.inventory.append(item)
            self.current_room.items.remove(item)
            print(f"{item} added to inventory.")
        else:
            print("Item not found.")

    def show_inventory(self):
        if self.inventory:
            print("Inventory:", ", ".join(self.inventory))
        else:
            print("Your inventory is empty.")


# --- Create Rooms ---
lab_entrance = Room("Lab Entrance", "A dark entrance with flickering lights.")
office = Room("Office", "A messy office with papers everywhere.")
storage = Room("Storage Room", "Boxes and lab equipment are stacked here.")

# --- Connect Rooms ---
lab_entrance.connect("north", office)
office.connect("south", lab_entrance)
office.connect("east", storage)
storage.connect("west", office)

# --- Add Items ---
office.items.append("keycard")

# --- Create Player ---
player = Player(lab_entrance)

# --- Game Loop ---
print("Welcome to Escape the Locked Lab!")
player.current_room.describe()

while True:
    command = input("\nEnter command: ").lower().split()

    if not command:
        continue

    if command[0] == "move" and len(command) > 1:
        player.move(command[1])

    elif command[0] == "take" and len(command) > 1:
        player.take_item(command[1])

    elif command[0] == "inventory":
        player.show_inventory()

    elif command[0] == "quit":
        print("Thanks for playing!")
        break

    else:
        print("Invalid command.")