
# Initializes the player and dungeon, then starts the game.
def main():
    print("===================================")
    print("     Welcome to Dungeon Escape")
    print("===================================\n")

    main_player = create_player()
    dungeon = create_dungeon()

    game_loop(main_player, dungeon)

# Creates and returns a dictionary containing the player's attributes.
def create_player():

    name = input("Enter your character name? ")

    attributes = {
        "Name": name,
        "Health": 100,
        "Gold": 0,
        "Attack": 20,
        "Level": 1,
        "Position": (1, 1),
        "Escaped": False
    }
    return attributes

# Displays the player's current attributes.
def display_stats(player):
    for key, value in player.items():
        print (f"{key}: {value}")

# Creates and returns the dungeon as a two-dimensional list.
def create_dungeon():
    dungeon = [
        ["#", "#", "#", "#", "#", "#", "#"],
        ["#", "P", ".", ".", ".", ".", "#"],
        ["#", ".", ".", "#", "E", ".", "#"],
        ["#", ".", ".", "#", ".", ".", "#"],
        ["#", ".", "G", ".", ".", ".", "#"],
        ["#", "H", ".", ".", ".", "X", "#"],
        ["#", "#", "#", "#", "#", "#", "#"]

    ]

    return dungeon

# Displays the dungeon map in the terminal.
def display_dungeon(dungeon):

    for row in dungeon:
        for column in row:
            print(column, end=" ")
        print()

# Handles user commands and keeps the game running until the player quits.
def game_loop(player, dungeon):

    moves = ["W", "A", "S", "D"]

    while player["Health"] > 0 and not player["Escaped"]:

        display_stats(player)

        display_dungeon(dungeon)

        user_input = input("Please choose W, A, S, D, Q: ").capitalize()

        if user_input in moves:
            move_player(player, dungeon, user_input)
        elif user_input == "Q":
            break
        else:
            print("Invalid command")

# Handles player movement and prevents movement into occupied spaces.
def move_player(player, dungeon, direction):

    # Retrieve the player's current coordinates.
    row, col = player["Position"]

    directions = {
        "W": (-1, 0),
        "A": (0, -1),
        "S": (1, 0),
        "D": (0, 1)
    }
    row_change, col_change = directions[direction]

    # Calculate the proposed coordinates based on the direction.
    new_row = row + row_change
    new_col = col + col_change

    # Retrieve the symbol at the proposed destination.
    destination = dungeon[new_row][new_col]

    # Check whether the destination is empty.
    if destination == ".":
        # Clear the player's previous location.
        dungeon[row][col] = "."

        # Place the player at the new location.
        dungeon[new_row][new_col] = "P"

        # Update the player's position in the dictionary.
        player["Position"] = (new_row, new_col)

        print("Movement allowed")

    elif destination == "E":
        print("You encounter an enemy")
        enemy = create_enemy()
        combat(player, enemy)
        if(enemy["Health"] <= 0):
            dungeon[new_row][new_col] = "."

    elif destination == "G":

        # Increase the player's gold by 25
        player["Gold"] += 25

        # Remove gold from the dungeon
        dungeon[new_row][new_col] = "."
        # Display collection message
        print("You collected 25 gold")

    elif destination == "H":
        player["Health"] += 25

        if player["Health"] >= 100:
            player["Health"] = 100
        dungeon[new_row][new_col] = "."
        print("You collected 25 health")

    elif destination == "X":
        player["Escaped"] = True
        print("Congratulations! You escaped the dungeon!")

    else:
        print("Movement blocked")

# Creates and returns a dictionary containing the enemy's attributes.
def create_enemy():

    # Create the enemy dictionary
    enemy = {
        "Name": "Goblin",
        "Health": 50,
        "Attack": 10
    }

    # Return the dictionary
    return enemy

# Handles combat between the player and the enemy.
def combat(player, enemy):

    while player["Health"] > 0 and enemy["Health"] > 0:

        # Implement the player's attack
        enemy["Health"] -= player["Attack"]

        # Check whether the enemy is still alive.
        if enemy["Health"] > 0:

            # Enemy attacks the player.
            player["Health"] -= enemy["Attack"]

    # Determine the winner.
    if enemy["Health"] <= 0:
        print("You defeated the enemy!")
    else:
        print("You have been defeated!")



main()