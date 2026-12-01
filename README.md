# Tic Tac Toe — Python Game, Playable Online

**A two-player Tic Tac Toe game built in Python, rebuilt as a website you can play in your browser.**

[![Play now](https://img.shields.io/badge/▶_Play_now-Live_game-2ea44f?style=for-the-badge)](https://hafezkhan.github.io/tictactoe/)

[![Tests](https://github.com/hafezkhan/tictactoe/actions/workflows/tests.yml/badge.svg)](https://github.com/hafezkhan/tictactoe/actions/workflows/tests.yml)
![Python](https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white)
![matplotlib](https://img.shields.io/badge/charts-matplotlib-11557C)
![JavaScript](https://img.shields.io/badge/web_version-JavaScript-F7DF1E?logo=javascript&logoColor=black)
![GitHub Pages](https://img.shields.io/badge/hosted_on-GitHub_Pages-222222?logo=github)

[![Tic Tac Toe preview](og.png)](https://hafezkhan.github.io/tictactoe/)

## Overview

Challenge a friend on the same screen or play against the computer. After every move, the game checks all rows, columns and diagonals for a winner and calls a draw when the board fills up. It handles invalid input and taken cells, and the turn only switches after a valid move.

Results are saved after each session and added to a leaderboard that sorts players by total wins. A bar chart shows how the scores compare.

## Features

- **Two game modes:** Person vs Person, or Person vs Computer
- **Win and draw detection** across all rows, columns and both diagonals
- **Input validation:** rejects invalid input and taken cells; the turn only switches after a valid move
- **Saved sessions:** results are appended to a CSV file after each session without overwriting earlier ones
- **Leaderboard** sorted by total wins
- **Bar chart** of total wins per player (matplotlib)

## Testing

A **pytest** suite of 13 tests covers the game logic: wins on every row, column and diagonal, draws, games still in progress, and move validation (letters, out-of-range numbers and taken cells). **GitHub Actions** runs it on every push.

## Project structure

```
├── index.html          # browser version of the game (GitHub Pages)
├── python/
│   ├── tictactoe.py        # original terminal game
│   └── test_tictactoe.py   # pytest suite (13 tests)
├── requirements.txt
└── .github/workflows/tests.yml
```

## Run it

```bash
git clone https://github.com/hafezkhan/tictactoe.git
cd tictactoe
pip install -r requirements.txt

cd python
python tictactoe.py     # play in the terminal
python -m pytest -v     # run the tests
```

Or [play it in your browser](https://hafezkhan.github.io/tictactoe/), no install needed.

## Skills demonstrated

Python · game logic with 2D lists · unit testing with pytest · tuples and sorting · input validation and error handling · CSV file persistence · data visualisation with matplotlib · translating a terminal program into a web app

## Author

Built by **Mohammed Hafez Khan**.
