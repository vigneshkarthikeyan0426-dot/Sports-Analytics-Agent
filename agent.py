"""Simple sports analytics agent.

This program reads player data from a CSV file,
asks the user a question in the terminal,
then responds to a few beginner-friendly commands.
"""

from __future__ import annotations

import csv


def load_players(file_path: str):
    """Read player data from a CSV file and return a list of rows."""
    players = []

    with open(file_path, newline="", encoding="utf-8") as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            players.append(row)

    return players


def show_top_players(players):
    """Display all players from the CSV in a simple table."""
    print("\nTop Players:\n")
    for player in players:
        print(
            f"Rank {player['rank']}: {player['name']} "
            f"({player['country']}) - {player['points']} points"
        )


def show_top_ranked_player(players):
    """Display the player with rank 1."""
    top_player = players[0]
    print("\nTop Ranked Player:\n")
    print(
        f"Rank {top_player['rank']}: {top_player['name']} "
        f"({top_player['country']}) - {top_player['points']} points"
    )


def ask_user_question():
    """Ask the user what they want to know."""
    question = input("\nWhat would you like to know? (for example: 'top players' or 'top ranked player'): ").strip().lower()
    return question


def main():
    """Main function that runs the simple agent."""
    # Load CSV data
    players = load_players("players.csv")

    # Ask the user a question
    question = ask_user_question()

    # Handle supported requests
    if question == "top players":
        show_top_players(players)
    elif question == "top ranked player":
        show_top_ranked_player(players)
    else:
        print("\nSorry, I can only help with 'top players' or 'top ranked player'.")


if __name__ == "__main__":
    main()
