"""Test a complete game round and replay in a real browser."""

import pytest
from playwright.sync_api import expect

import app as web


@pytest.mark.e2e
def test_round_and_replay(page, live_server, monkeypatch):
    """Verify that the player can complete two independent rounds."""

    # Make the computer choose paper.
    monkeypatch.setattr(web.random, "choice", lambda moves: "paper")

    # Open the game in a real browser.
    page.goto(live_server)

    # First round: rock against paper.
    page.locator('button[value="rock"]').click()

    expect(page.locator("#game-heading")).to_have_text("Computer wins")
    expect(page.locator(".choice-value").nth(0)).to_contain_text("Rock")
    expect(page.locator(".choice-value").nth(1)).to_contain_text("Paper")

    # Second round: scissors against paper.
    page.locator('button[value="scissors"]').click()

    expect(page.locator("#game-heading")).to_have_text("You win!")
    expect(page.locator(".choice-value").nth(0)).to_contain_text("Scissors")
    expect(page.locator(".choice-value").nth(1)).to_contain_text("Paper")
