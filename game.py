"""Determine the winner of a Rock, Paper, Scissors round."""


def determine_winner(player: str, computer: str) -> str:
    """Return the result from the player's perspective."""

    if player == computer:
        return "tie"

    winning_combinations = {
        ("rock", "scissors"),
        ("paper", "rock"),
        ("scissors", "paper"),
    }

    if (player, computer) in winning_combinations:
        return "win"

    return "lose"
