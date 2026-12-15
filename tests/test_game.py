"""Test the Rock, Paper, Scissors game rules."""

import pytest

import app as web
from game import determine_winner


@pytest.mark.unit
@pytest.mark.parametrize(
    "player, computer, expected",
    [
        ("rock", "rock", "tie"),
        ("rock", "paper", "lose"),
        ("rock", "scissors", "win"),
        ("paper", "rock", "win"),
        ("paper", "paper", "tie"),
        ("paper", "scissors", "lose"),
        ("scissors", "rock", "lose"),
        ("scissors", "paper", "win"),
        ("scissors", "scissors", "tie"),
    ],
)
def test_determine_winner(player, computer, expected):
    """Verify all nine possible game outcomes."""
    assert determine_winner(player, computer) == expected


@pytest.mark.integration
def test_play_round(monkeypatch):
    """Verify the server returns both moves and the correct result."""

    # Make the computer choose paper.
    monkeypatch.setattr(web.random, "choice", lambda moves: "paper")

    client = web.app.test_client()

    # Submit rock as the player's choice.
    response = client.post("/", data={"move": "rock"})

    assert response.status_code == 200

    html = response.get_data(as_text=True)

    assert 'data-outcome="lose"' in html
    assert "Computer wins" in html
    assert 'class="choice-value">Rock' in html
    assert 'class="choice-value">Paper' in html
