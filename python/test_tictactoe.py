"""Tests for the Tic Tac Toe game logic in tictactoe.py."""

import pytest
from tictactoe import check_winner, get_move


def empty_board():
    return [["_"] * 3 for _ in range(3)]


@pytest.mark.parametrize("row", [0, 1, 2])
def test_row_win(row):
    board = empty_board()
    board[row] = ["X", "X", "X"]
    assert check_winner(board) == "X"


@pytest.mark.parametrize("col", [0, 1, 2])
def test_column_win(col):
    board = empty_board()
    for r in range(3):
        board[r][col] = "O"
    assert check_winner(board) == "O"


def test_diagonal_wins():
    board = empty_board()
    for i in range(3):
        board[i][i] = "X"
    assert check_winner(board) == "X"

    board = empty_board()
    for i in range(3):
        board[i][2 - i] = "O"
    assert check_winner(board) == "O"


def test_draw_when_board_is_full():
    board = [["X", "O", "X"],
             ["X", "O", "O"],
             ["O", "X", "X"]]
    assert check_winner(board) == "draw"


def test_game_continues_while_cells_are_empty():
    assert check_winner(empty_board()) is None
    board = empty_board()
    board[0][0] = "X"
    board[1][1] = "O"
    assert check_winner(board) is None


def feed(monkeypatch, answers):
    """Make input() return the given answers one by one."""
    answers = iter(answers)
    monkeypatch.setattr("builtins.input", lambda prompt="": next(answers))


def test_get_move_accepts_valid_cell(monkeypatch):
    feed(monkeypatch, ["1", "2"])
    assert get_move(empty_board(), "Player 1") == (1, 2)


def test_get_move_rejects_letters(monkeypatch, capsys):
    feed(monkeypatch, ["a", "0", "0"])
    assert get_move(empty_board(), "Player 1") == (0, 0)
    assert "Invalid input" in capsys.readouterr().out


def test_get_move_rejects_out_of_bounds(monkeypatch, capsys):
    feed(monkeypatch, ["3", "0", "0", "-1", "2", "2"])
    assert get_move(empty_board(), "Player 1") == (2, 2)
    assert "Out of bounds" in capsys.readouterr().out


def test_get_move_rejects_taken_cell(monkeypatch, capsys):
    board = empty_board()
    board[0][0] = "X"
    feed(monkeypatch, ["0", "0", "0", "1"])
    assert get_move(board, "Player 2") == (0, 1)
    assert "already occupied" in capsys.readouterr().out
