def ask(prompt, options):
    """Ask until the player types one of the options in a list. Return that option."""
    while True:
        choice = input(prompt).lower().strip()
        if choice in options:
            return choice          # a break that brings something back
        print("I do not understand. Try again.")

def print_banner():
    """Print the title banner."""
    print()
    print("==============================")
    print("      THE ABANDONED GATE")
    print("==============================")

def describe_room(name, lines):
    """Print a room heading, then each line of its description."""
    print()
    print(f"--- {name} ---")
    for line in lines:
        print(line)

def show_inventory(inventory):
    """Print everything the player is carrying."""
    print("You are carrying:")
    for item in inventory:
        print("-", item)
