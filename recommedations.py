def main():
    difficulty = input("Difficut or Casual?")
    players = input("Multiplayer or Single-player?")

    if difficulty == "Difficult":
        if players == "Multiplayer":
            recommend("Poker")
        elif players == "Single-player":
            recommend("Klondike")
        else:
            print("Enter a valid players")
    elif difficulty == "Casual":
        if players == "Multiplayer":
            recommend("Uno")
        elif players == "Single-player":
            recommend("Solitaire")
        else:
            print("Enter a valid players")
    else:
        print("Enter a valid difficulty")


def recommend(game):
    print("You might like to play " , game , "!")

main()