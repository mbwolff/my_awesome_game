# ---------------------------------------------------------------------------
# Here we import our game utilities from game_utils.py
# ---------------------------------------------------------------------------
from game_utils import describe_room, ask, show_inventory, print_banner

# ---------------------------------------------------------------------------
# This is the game. The room functions are specific to this game (the
# functions will not be used by other games, only this one).
# ---------------------------------------------------------------------------
def gate(inventory):
    """Play one turn at the gate. Return the name of the next room."""
    describe_room("THE GATE", [
        "Rusted iron bars. A locked door in the wall. A ladder",
        "leads north, down into the dark. The wall looks climbable.",
    ])
    choice = ask("North, open door, or climb wall? ",
                 ["north", "open door", "climb wall"])
    if choice == "north":
        print("You climb down into the cellar.")
        return "cellar"
    if choice == "open door":
        if "rusty key" in inventory:
            print("The door swings open.")
            print("Sunlight. Grass. The way home. YOU WIN.")
            return "win"
        print("Locked. There must be a key somewhere below.")
        return "gate"
    print("The stones crumble under your hands.")
    print("You fall. GAME OVER.")
    return "lose"


def cellar(inventory):
    """Play one turn in the cellar. Return the name of the next room."""
    describe_room("THE CELLAR", [
        "Damp stone. Something glints in the straw.",
        "A ladder leads south, back up to the gate.",
    ])
    choice = ask("Take key, look, or south? ", ["take key", "look", "south"])
    if choice == "take key":
        if "rusty key" in inventory:
            print("You already have it.")
        else:
            inventory.append("rusty key")   # changes what is IN the backpack
            print("You pick up the rusty key.")
        return "cellar"
    if choice == "look":
        show_inventory(inventory)
        return "cellar"
    print("You climb back up to the gate.")
    return "gate"


def play_game():
    """Play one full game, from the gate to an ending."""
    current_room = "gate"
    inventory = []
    print_banner()
    while current_room != "win" and current_room != "lose":
        if current_room == "gate":
            current_room = gate(inventory)
        elif current_room == "cellar":
            current_room = cellar(inventory)


# ---------------------------------------------------------------------------
# The whole program, in four lines
# ---------------------------------------------------------------------------
while True:
    play_game()
    if ask("Play again? (y/n) ", ["y", "n"]) == "n":
        print("Thanks for playing.")
        break