# Tic Tac Toe CLI

This repository contains a classic game of Tic Tac Toe implemented for the command line. It's a fun way to practice Python control flow, user input handling, and simple game logic. Two players take turns marking the spaces in a 3×3 grid until one of them wins or the game ends in a tie.

## How to play

1. Make sure you have Python installed on your machine.
2. Clone this repository or download the project files.
3. Run the script from a terminal:

```bash
python tic_tac_toe.py
```

4. Players are prompted to enter a position number (1–9) corresponding to the board squares. The first player uses `X` and the second uses `O`.
5. The game ends when one player gets three of their marks in a row (horizontally, vertically or diagonally) or all squares are filled without a winner.

## Features

- **Text‑based UI:** The board is displayed in a simple ASCII format, making it easy to see the game state.
- **Input validation:** Prevents players from choosing invalid or already occupied squares.
- **Win and tie detection:** Checks all winning combinations and ends the game appropriately.

This project was created as a learning exercise to improve programming skills in Python. Feel free to fork it, improve the interface, or add an AI opponent!