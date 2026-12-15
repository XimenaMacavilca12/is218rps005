# Rock, Paper, Scissors

## RPS-001: Play a round

**Purpose:** one person plays a quick round against the computer.

- Choose rock, paper, or scissors. The computer chooses one move for that round.
- Display both choices and the result: **You win!**, **Computer wins**, or **It’s a tie**.
- Choosing again starts an independent round. No score or saved history.
- Keep the supplied interface and server. Name/color changes can wait until the rules work.

### Expected results

Results are from the **player’s perspective**. `determine_winner(player, computer)` in `game.py` returns `win`, `lose`, or `tie`. Inputs are the lowercase moves below; the supplied server rejects other choices.

| Player | Computer | Expected return |
| --- | --- | --- |
| rock | rock | tie |
| rock | paper | lose |
| rock | scissors | win |
| paper | rock | win |
| paper | paper | tie |
| paper | scissors | lose |
| scissors | rock | lose |
| scissors | paper | win |
| scissors | scissors | tie |

### Agreed plan

- The goal is to allow the player to complete one round of
  Rock, Paper, Scissors against the computer.
- If I choose Rock and the computer chooses Paper, the computer
  wins and I lose because paper covers rock.
- The server should reject any choice other than Rock, Paper
  or Scissors. For example, entering "fire" should return
  an HTTP 400 error with a helpful message.
- The game should display both choices and the correct result.
- Choosing again should start a new independent round.
- We will test all nine possible outcomes, valid and invalid
  requests, and browser gameplay and replay.
- We will keep the existing interface without adding scoring,
  storage, accounts or additional frameworks.

### Checks

Before coding, agree this small test plan with AI:

| Level | Cases and evidence |
| --- | --- |
| Unit — positive | All nine literal expected results above, including valid losses and ties. |
| Integration — positive | A submitted round uses the real rule function and displays both choices and the correct result. Fix the computer choice for the test. |
| Integration — negative | Reuse supplied missing/unsupported-move tests: HTTP 400 and a helpful explanation, without calling the rules. A crash is not the intended result. |
| E2E — positive | Add a real-browser round and replay in tests/e2e/test_round.py using the supplied live_server/page fixtures. Fix only the computer choice; use real rules and real HTTP. |

Use `unit`, `integration`, and `e2e` pytest markers. Run `.venv/bin/python check.py` for Black, Pylint, fast tests, and browser checks; then review the diff. Keep shared settings and meaningful assertions intact. The student still plays, inspects a rule and its test, and gives feedback. Browser automation does not establish every aspect of usability or application performance.

### Work record

- Issue: [RPS-001](https://github.com/XimenaMacavilca12/is218rps005/issues/1)
- Pull request: [RPS-001 #2](https://github.com/XimenaMacavilca12/is218rps005/pull/2)
- CI run: [Python checks for the game and tests](https://github.com/XimenaMacavilca12/is218rps005/actions/runs/49455544222)

### Implementation

I implemented the determine_winner function to check all nine
possible outcomes from the player's perspective. The game
displays both choices and the correct result. Each new round
is independent of the previous round.

### Code and test files

- [Game Logic](game.py)
- [Unit and Integration Tests](tests/test_game.py)
- [Browser Tests](tests/e2e/test_round.py)

### Automated testing results

I ran the full `.venv/bin/python check.py` command.

- Black formatting: Passed
- Pylint code analysis: Passed
- Non-browser tests: 23 passed
- Chromium browser tests: 6 passed
- Total: 29 tests passed

### Test explanation

The test case ("rock", "paper", "lose") would detect a bug
where the game reports a win or tie for the human player
when the human player plays rock and the computer plays
paper. The computer wins because paper beats rock.

### Manual browser observation

I chose paper and the computer chose scissors. The computer
won, which makes sense because scissors cut paper.

I was able to play another round without refreshing the
website. The keyboard controls also worked properly. I found
it easier to use the keyboard than moving my cursor over
the buttons each time.


### AI assistance

ChatGPT helped plan the round, write the rules and tests, simplify the winning conditions after Pylint flagged them, and prepare the pull request and evidence. I reviewed the matchup, ran the checks locally and played the game with keyboard controls.
