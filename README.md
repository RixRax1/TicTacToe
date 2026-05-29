# Tic Tac Toe

A text-based Tic Tac Toe game built with Python. The game runs in the command line and supports both two-player mode and a simple computer opponent.

## Features

- Command-line game board
- Two-player mode
- Optional player vs computer mode
- Input validation for invalid or occupied squares
- Win detection for rows, columns, and diagonals
- Draw detection
- Option to play again after each round

## How to Run

Make sure Python is installed, then run:

```bash
python3 main.py
```

Choose a game mode:

```text
1. Two players
2. Play against the computer
```

Players choose a square from `1` to `9`:

```text
  +-----+-----+-----+
  |  1  |  2  |  3  |
  +-----+-----+-----+
  |  4  |  5  |  6  |
  +-----+-----+-----+
  |  7  |  8  |  9  |
  +-----+-----+-----+
```

Marked squares are displayed like this:

```text
  +-----+-----+-----+
  | [X] |  2  | [O] |
  +-----+-----+-----+
```

## Project Reflection

I approached this project by first breaking the game down into smaller parts: displaying the board, getting player input, checking for a winner, checking for a draw, and switching turns. This made the project easier to manage because I could focus on one piece of logic at a time.

The easiest part was creating the game board and allowing two players to choose squares. The harder part was making sure the game correctly detected wins in rows, columns, and diagonals. Adding input validation was also important so the game would not crash if the player typed something invalid.

My biggest learning from this project was how useful functions are for organizing code. By separating the game into smaller functions, the code became easier to read, test, and improve. I also learned more about using lists to represent a game board and checking different winning combinations.

Next time, I would plan the structure before writing the full program and maybe add more features earlier, such as score tracking or a smarter AI player. I would also spend more time testing edge cases, like invalid input and full-board draws.

## Possible Improvements

- Add score tracking across multiple rounds
- Add player names
- Improve the computer opponent with a minimax algorithm
- Add automated tests
