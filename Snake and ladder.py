import random

# Define snakes and ladders
SNAKES = {98: 78, 92: 72, 67: 47, 59: 39, 37: 17, 5: 2}
LADDERS = {4: 14, 9: 31, 20: 38, 28: 84, 40: 59, 63: 81, 71: 91}

# Roll the dice
def roll_dice():
    return random.randint(1, 6)

# Function to handle a player's move
def take_turn(player_name, position):
    input(f"\nPress Enter for {player_name}'s turn... ⏭️ ")
    dice = roll_dice()
    print(f"{player_name} rolled 🎲: {dice}")

    position += dice

    # If score exceeds 100, revert
    if position > 100:
        position -= dice

    # Check for snakes 🐍 or ladders 🪜
    if position in SNAKES:
        print(f"😢 OHO! You got bitten by a snake 🐍 Slide down from {position} to {SNAKES[position]}!")
        position = SNAKES[position]
    elif position in LADDERS:
        print(f"🥳 WOO! You found a ladder 🪜 Climb up from {position} to {LADDERS[position]}!")
        position = LADDERS[position]

    print(f"📍 {player_name}'s new position: {position}")
    print("----------------------------------------------")
    return position

#  Main game loop
def play_game():
    print("🎲 Welcome to the Snake and Ladder Game 🐍🪜\n")

    player1 = input("🧑 Please Enter First Player Name: ")
    player2 = input("🧑 Please Enter Second Player Name: ")

    positions = {player1: 0, player2: 0}

    while True:
        # Player 1 turn
        positions[player1] = take_turn(player1, positions[player1])
        if positions[player1] == 100:
            print(f"\n🎉🎉🥳 Congratulations {player1}, You won the game! 🥳🎉🎉")
            print(f"😢 Sorry {player2}, You lost the game! 😢")
            break

        # Player 2 turn
        positions[player2] = take_turn(player2, positions[player2])
        if positions[player2] == 100:
            print(f"\n🎉🎉🥳 Congratulations {player2}, You won the game! 🥳🎉🎉")
            print(f"😢 Sorry {player1}, You lost the game! 😢")
            break

# Start the game
if __name__ == "__main__":
    play_game()
