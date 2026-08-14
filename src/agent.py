"""Sports analytics agent logic."""

from __future__ import annotations


def analyze_players(players):
    """Return a simple summary of the player dataset."""
    if not players:
        return {"total_players": 0, "average_age": 0.0}

    ages = [player.get("age", 0) for player in players]
    average_age = sum(ages) / len(ages)

    return {
        "total_players": len(players),
        "average_age": round(average_age, 2),
    }
