"""Tic Tac Toe - a two-player terminal game with saved scores and a leaderboard chart."""

import csv
import os
import random
from datetime import datetime

import matplotlib.pyplot as plt

player1_wins = 0  # Player 1 wins this session
player2_wins = 0  # Player 2 wins this session


def print_board(board):
    """Shows the board with row and column numbers."""
    print("  0 1 2")  # column numbers
    for i in range(3):
        print(i, " ".join(board[i]))  # row number + row


def check_winner(board):
    """Checks if X or O won, if it's a draw, or if the game keeps going."""
    lines = [
        board[0], board[1], board[2],  # 3 rows
        [board[0][0], board[1][0], board[2][0]],  # 3 columns
        [board[0][1], board[1][1], board[2][1]],
        [board[0][2], board[1][2], board[2][2]],
        [board[0][0], board[1][1], board[2][2]],  # 2 diagonals
        [board[0][2], board[1][1], board[2][0]],
    ]
    for line in lines:
        if line == ["X", "X", "X"]:
            return "X"
        if line == ["O", "O", "O"]:
            return "O"
    for row in board:
        if "_" in row:
            return None  # game still going
    return "draw"  # board full, no winner


def pvp():
    """Plays one game between two people and returns who won."""
    board = [["_"] * 3 for _ in range(3)]  # empty 3x3 board
    symbol = "X"  # X goes first
    print_board(board)
    while True:
        name = "Player 1" if symbol == "X" else "Player 2"
        row, col = get_move(board, name)
        board[row][col] = symbol
        print_board(board)
        result = check_winner(board)
        if result == "X":
            print("Player 1 wins!")
            return "player1"
        if result == "O":
            print("Player 2 wins!")
            return "player2"
        if result == "draw":
            print("It's a draw!")
            return "draw"
        symbol = "O" if symbol == "X" else "X"  # switch turns


def pvc():
    """Plays one game against the computer, which picks random empty spots."""
    board = [["_"] * 3 for _ in range(3)]  # empty 3x3 board
    symbol = "X"  # human goes first
    print_board(board)
    while True:
        if symbol == "X":
            row, col = get_move(board, "Player 1")
        else:
            row, col = random.randint(0, 2), random.randint(0, 2)
            while board[row][col] != "_":  # pick again if taken
                row, col = random.randint(0, 2), random.randint(0, 2)
            print("Computer plays:", row, col)
        board[row][col] = symbol
        print_board(board)
        result = check_winner(board)
        if result == "X":
            print("You win!")
            return
        if result == "O":
            print("Computer wins!")
            return
        if result == "draw":
            print("It's a draw!")
            return
        symbol = "O" if symbol == "X" else "X"  # switch turns


def save_game_result(player1_wins, player2_wins):
    """Adds today's date and the scores to the CSV without deleting old results."""
    timestamp = datetime.now().strftime("%Y-%m-%d")
    new_file = not os.path.exists("tictactoe_results.csv")
    try:
        with open("tictactoe_results.csv", "a", newline="") as file:  # append keeps old history
            writer = csv.writer(file)
            if new_file:
                writer.writerow(["date", "player1_wins", "player2_wins"])  # header only once
            writer.writerow([timestamp, player1_wins, player2_wins])
        print("Results saved to", os.path.abspath("tictactoe_results.csv"))
    except OSError:  # file is open elsewhere or the folder is read-only
        print("Could not save. Close tictactoe_results.csv if it's open (e.g. in Excel) and try again.")


def summary():
    """Shows total wins from the CSV plus this session, with a bar chart."""
    total1 = player1_wins  # start with this session's wins
    total2 = player2_wins
    if os.path.exists("tictactoe_results.csv"):
        with open("tictactoe_results.csv", "r") as file:
            for row in csv.DictReader(file):  # add saved wins from the CSV
                total1 += int(row["player1_wins"])
                total2 += int(row["player2_wins"])
    scores = [(total1, "Player 1"), (total2, "Player 2")]  # (wins, name) tuples
    scores.sort(reverse=True)  # leader first

    names = []
    wins = []
    for score in scores:
        print(score[1], "total wins:", score[0])
        names.append(score[1])
        wins.append(score[0])

    plt.bar(names, wins)
    plt.title("Tic Tac Toe Wins")
    plt.xlabel("Players")
    plt.ylabel("Total Wins")
    plt.show()


def main():
    """Runs the menu and keeps track of PvP scores."""
    global player1_wins, player2_wins
    pvp_played = False
    while True:
        print("1. Play Person vs Person (PvP)")
        print("2. Play Person vs Computer (PvC)")
        print("3. View Score Summary & Charts")
        print("4. Save & Exit")
        choice = input("Choose an option: ")
        if choice == "1":
            pvp_played = True
            winner = pvp()
            if winner == "player1":
                player1_wins += 1
            elif winner == "player2":
                player2_wins += 1
        elif choice == "2":
            pvc()  # practice mode, not scored
        elif choice == "3":
            summary()
        elif choice == "4":
            if pvp_played:  # save only if a scored game was played
                save_game_result(player1_wins, player2_wins)
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Enter 1-4.")


def get_move(board, name):
    """Keeps asking the player until they pick a valid, empty cell."""
    while True:
        try:
            row = int(input(name + " row (0-2): "))
            col = int(input(name + " col (0-2): "))
        except ValueError:  # letters or symbols
            print("Invalid input: Please enter a number between 0 and 2")
            continue
        if row < 0 or row > 2 or col < 0 or col > 2:
            print("Out of bounds: Please enter a number between 0 and 2")
        elif board[row][col] != "_":
            print("Cell is already occupied! Choose another cell.")
        else:
            return row, col  # valid move as a (row, col) tuple


if __name__ == "__main__":
    main()
