"""Application entry point for the sports analytics agent."""

from __future__ import annotations

import pandas as pd

from agent import analyze_players


def main():
    """Load data and print a quick summary."""
    df = pd.read_csv("data/players.csv")
    summary = analyze_players(df.to_dict(orient="records"))
    print(summary)


if __name__ == "__main__":
    main()
