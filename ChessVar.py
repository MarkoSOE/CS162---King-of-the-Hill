# Author: Marko Al-Hamadani
# GitHub username: MarkoSOE
# Date:
# Description:


class ChessVar:
    """docstring for ChessVar."""

    def __init__(self):
        self._current_board = [
            ["r", "n", "b", "q", "k", "b", "n", "r"],
            ["p", "p", "p", "p", "p", "p", "p", "p"],
            [" ", " ", " ", " ", " ", " ", " ", " "],
            [" ", " ", " ", " ", " ", " ", " ", " "],
            [" ", " ", " ", " ", " ", " ", " ", " "],
            [" ", " ", " ", " ", " ", " ", " ", " "],
            ["P", "P", "P", "P", "P", "P", "P", "P"],
            ["R", "N", "B", "Q", "K", "B", "N", "R"],
        ]
        # Create players
        self._white_player = Player("white")
        self._black_player = Player("black")

    def get_board(self):
        return self._current_board


class Player:
    def __init__(self, color):
        self._color = color

    def get_player_color(self):
        return self._color


class ChessPiece:
    def __init__(self, current_position, piece_color, piece_type):
        self._current_position = current_position
        self._piece_color = piece_color
        self._piece_type = piece_type
