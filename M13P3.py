def print_players(players):
    print(f"{'Player':<15}{'Average':>10}")

    for name, average in players.items():
        print(f"{name:<15}{average:>10.3f}")


players = {}

with open("players.txt", "r") as file:
    for line in file:
        name, average = line.strip().split(",")
        players[name] = float(average)

print_players(players)
