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
        # I think here we can take a given piece and return all valid moves
        # lets try some recursion
        if ord(square_move_from[0] - 96) > len(self._current_board[0]) - 1:
            return False
        if square_move_from[1] > len(self._current_board) - 1:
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
