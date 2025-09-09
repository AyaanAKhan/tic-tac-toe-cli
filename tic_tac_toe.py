"""
Tic Tac Toe CLI Game
====================

This module implements a simple Tic Tac Toe game that two players can play in the
terminal.  The board is represented by a list of strings, and players take turns
entering the number of the square they wish to occupy. The game checks for
winning conditions after each move and announces the result when the game
concludes.
"""

from typing import List


def print_board(board: List[str]) -> None:
    """Print the current game board in a human-friendly format."""
    print()
    print(f" {board[0]} | {board[1]} | {board[2]}")
    print("---+---+---")
    print(f" {board[3]} | {board[4]} | {board[5]}")
    print("---+---+---")
    print(f" {board[6]} | {board[7]} | {board[8]}")
    print()


def check_win(board: List[str], mark: str) -> bool:
    """Return True if the given mark has a winning combination on the board."""
    win_combos = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],  # rows
        [0, 3, 6], [1, 4, 7], [2, 5, 8],  # columns
        [0, 4, 8], [2, 4, 6]             # diagonals
    ]
    return any(all(board[i] == mark for i in combo) for combo in win_combos)


def is_full(board: List[str]) -> bool:
    """Return True if all positions on the board have been played."""
    return all(pos in {"X", "O"} for pos in board)


def main() -> None:
    """Run the Tic Tac Toe game loop."""
    board: List[str] = [str(i) for i in range(1, 10)]
    current_player = "X"
    while True:
        print_board(board)
        position = input(f"Player {current_player}, choose a position (1-9): ")
        if not position.isdigit() or not 1 <= int(position) <= 9:
            print("Invalid input, please choose a number between 1 and 9.")
            continue
        idx = int(position) - 1
        if board[idx] in {"X", "O"}:
            print("Position already taken. Try again.")
            continue
        board[idx] = current_player
        if check_win(board, current_player):
            print_board(board)
            print(f"Congratulations! Player {current_player} wins!")
            break
        if is_full(board):
            print_board(board)
            print("It's a tie!")
            break
        # Switch players
        current_player = "O" if current_player == "X" else "X"
    print("Thanks for playing!")


if __name__ == "__main__":
    main()