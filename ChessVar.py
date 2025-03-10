# Author: Marko Al-Hamadani
# GitHub username: MarkoSOE
# Date:
# Description:


from _typeshed import OpenBinaryModeUpdating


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

        # 0 for white, 1 for black
        self._whose_turn = 0

    def __repr__(self):
        return ""

    def get_board(self):
        return self._current_board

    def make_move(self, square_moved_from, square_moved_to):
        # find what piece is being moved
        piece_being_moved = ""
        listvalue = []
        if "1" in square_moved_from:
            listvalue = self._current_board[7]
        elif "2" in square_moved_from:
            print(self._current_board[6])
            listvalue = self._current_board[6]
        elif "3" in square_moved_from:
            listvalue = self._current_board[5]
        elif "4" in square_moved_from:
            listvalue = self._current_board[4]
        elif "5" in square_moved_from:
            listvalue = self._current_board[3]
        elif "6" in square_moved_from:
            listvalue = self._current_board[2]
        elif "7" in square_moved_from:
            listvalue = self._current_board[1]
        elif "8" in square_moved_from:
            listvalue = self._current_board[0]

        piece_being_moved = listvalue[ord(square_moved_from[0]) - 96]

        if piece_being_moved.isupper():
            self._whose_turn = 0
        else:
            self._whose_turn = 1

        return piece_being_moved

    def is_valid_move(self, piece, color, square_move_from, square_move_to):
        # list out string coordinates to int for use in lists
        square_to_x = ord(square_move_to[0] - ord("a"))
        square_from_x = ord(square_move_from[0] - ord("a"))
        square_to_y = int(square_move_to[1] - 1)
        square_from_y = int(square_move_from[1] - 1)

        # check to see if coordinates are out of bounds
        if square_from_x > 8 or square_from_x < 0:
            return False
        if square_from_y > 8 or square_from_y < 0:
            return False
        if square_to_x > 8 or square_to_x < 0:
            return False
        if square_to_y > 8 or square_to_y < 0:
            return False

        # check to see if user is selecting their own piece
        if (
            color == "black"
            and self._current_board[square_from_x][square_from_y].isupper()
        ) or (
            color == "white"
            and self._current_board[square_from_x][square_from_y].islower()
        ):
            return False

        # making sure piece matches what is on the square
        if self._current_board[square_from_x][square_from_y] != piece.lower():
            return False

        # check if there's another piece of the same color in the square we're trying to move to
        if self._current_board[square_from_x][square_from_y] != " ":
            if (
                color == "white"
                and self._current_board[square_from_x][square_from_y].isupper()
            ) or (
                color == "black"
                and self._current_board[square_from_x][square_from_y].isupper()
            ):
                return False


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


game = ChessVar()
print(game.make_move("d2", "d4"))
print(game)
