# Rock-Paper-Scissors — Predictive Console Game

A simple console-based Rock-Paper-Scissors game that predicts the player's next move based on frequency counts and plays against the player. The first to reach 10 points wins.

## How it works
- The computer keeps counters for the player's historical moves: `count_rock`, `count_paper`, `count_sci`.
- The computer predicts the player's next move using [`project.prediction`](project.py) and chooses the winning response.
- Scores are updated by [`project.update_score`](project.py) and move counts by [`project.update_count`](project.py).
- Game flow and I/O are implemented in [project.py](project.py).

## Usage
Run the game with Python 3:
```sh
python 