# Author: Marko Al-Hamadani
# GitHub username: MarkoSOE
# Date: 13/03/2025
# Description: Chess game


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
        self._winning_squares = [[3, 4], [4, 4], [3, 5], [4, 5]]

        self._game_state = "UNFINISHED"

        # 0 for white, 1 for black
        self._whose_turn = 0

    def __repr__(self):
        return ""

    def set_game_state(self, state):
        self._game_state = state
        pass

    def get_game_state(self):
        return self._game_state

    def get_board(self):
        # current_board = self._current_board
        # for line in current_board:
        #     print(*line)
        return self._current_board

    def make_move(self, square_moved_from, square_moved_to):

        print(f"For debugging: move is - {square_moved_from},{square_moved_to}")

        square_to_x = ord(square_moved_to[0]) - ord("a")
        square_from_x = ord(square_moved_from[0]) - ord("a")
        square_to_y = 8 - int(square_moved_to[1])
        square_from_y = 8 - int(square_moved_from[1])

        print(
            f"the coordinates are from {square_from_x},{square_from_y} to {square_to_x},{square_to_y}"
        )

        piece_being_moved = self._current_board[square_from_y][square_from_x]
        print(f"Piece being moved: {piece_being_moved}")

        piece_color = "black" if piece_being_moved.islower() else "white"
        print(f"Piece color: {piece_color}")

        if self._whose_turn == 0 and piece_being_moved.islower():
            print(f"trying to move a piece that's not your own")
            return False
        elif self._whose_turn == 1 and piece_being_moved.isupper():
            print(f"trying to move a piece that's not your own")
            return False

        if self.is_valid_move(
            piece_being_moved, piece_color, square_moved_from, square_moved_to
        ):
            print("move has been determined to be valid")
            self._current_board[square_to_y][square_to_x] = piece_being_moved
            self._current_board[square_from_y][square_from_x] = " "

            # Checking win condition of king capture
            if (
                self._current_board[square_to_y][square_to_x] == "k"
                and self._whose_turn == 0
            ):
                # print(
                #     "CONGRATULATIONS! White king has captured Black king. White has won"
                # )
                self.set_game_state("WHITE_WON")
                return True

            elif (
                self._current_board[square_to_y][square_to_x] == "K"
                and self._whose_turn == 1
            ):
                # print(
                #     "CONGRATULATIONS! Black king has captured White king. Black has won"
                # )
                self.set_game_state("BLACK_WON")
                return True

            self._whose_turn = 1 - self._whose_turn
            return True
        else:
            print("move has been determined to be invalid")
            return False

    def is_valid_move(self, piece, color, square_move_from, square_move_to):

        # list out string coordinates to int for use in lists
        square_to_x = ord(square_move_to[0]) - ord("a")
        square_from_x = ord(square_move_from[0]) - ord("a")
        square_to_y = 8 - int(square_move_to[1])
        square_from_y = 8 - int(square_move_from[1])

        # check to see if coordinates are out of bounds
        if square_from_x > 8 or square_from_x < 0:
            print(f"out of bounds")
            return False
        if square_from_y > 8 or square_from_y < 0:
            print(f"out of bounds")
            return False
        if square_to_x > 8 or square_to_x < 0:
            print(f"out of bounds")
            return False
        if square_to_y > 8 or square_to_y < 0:
            print(f"out of bounds")
            return False

        # making sure piece matches what is on the square
        if self._current_board[square_from_y][square_from_x].upper() != piece.upper():
            print(
                f"piece {piece.lower()} is not what is on the square. I am reading that {self._current_board[square_from_y][square_from_x]} is there"
            )
            return False

        # check if there's another piece of the same color in the square we're trying to move to
        if self._current_board[square_to_y][square_to_x] != " ":
            if (
                color == "white"
                and self._current_board[square_to_y][square_to_x].isupper()
            ) or (
                color == "black"
                and self._current_board[square_to_y][square_to_x].islower()
            ):
                print(
                    "there's another piece of the same color in the square you're trying to move to"
                )
                return False

        if piece.lower() == "p":
            return self.pawn_possible_moves(
                color, square_from_x, square_from_y, square_to_x, square_to_y
            )
        elif piece.lower() == "n":
            return self.knight_possible_moves(
                square_from_x, square_from_y, square_to_x, square_to_y
            )
        elif piece.lower() == "r":
            return self.rook_possible_moves(
                square_from_x, square_from_y, square_to_x, square_to_y
            )
        elif piece.lower() == "b":
            return self.bishop_possible_moves(
                square_from_x, square_from_y, square_to_x, square_to_y
            )
        elif piece.lower() == "q":
            return self.queen_possible_moves(
                square_from_x, square_from_y, square_to_x, square_to_y
            )
        elif piece.lower() == "k":
            return self.king_possible_moves(
                square_from_x, square_from_y, square_to_x, square_to_y
            )
        else:
            print("Move has been determined to be invalid")
            return False

    def pawn_possible_moves(
        self, color, square_from_x, square_from_y, square_to_x, square_to_y
    ):
        possible_moves = []
        # if pawn is in starting position it can move either 1 or 2 forward
        if color == "white" and square_from_y == 6:
            if self._current_board[square_from_y - 2][square_from_x] == " ":
                possible_moves.append([square_from_x, square_from_y - 2])
            if self._current_board[square_from_y - 1][square_from_x] == " ":
                possible_moves.append([square_from_x, square_from_y - 1])
            for x in range(square_from_x - 1, square_from_x + 2, 2):
                # print(f"checking diagonal from {square_from_x-1} to {square_from_x +1}")
                # print(f"want to look at {square_from_y-1}")
                try:

                    if (
                        self._current_board[square_from_y - 1][x] != " "
                        and self._current_board[square_from_y - 1][x].islower()
                    ):
                        possible_moves.append([x, square_from_y - 1])
                except IndexError:
                    continue
        elif color == "white":
            # looking right in front of the pawn
            if self._current_board[square_from_y - 1][square_from_x] == " ":
                possible_moves.append([square_from_x, square_from_y - 1])
            for x in range(square_from_x - 1, square_from_x + 2, 2):
                # print(f"checking diagonal from {square_from_x-1} to {square_from_x +1}")
                # print(f"want to look at y: {square_from_y-1} x: {x}")
                try:
                    if (
                        self._current_board[square_from_y - 1][x] != " "
                        and self._current_board[square_from_y - 1][x].islower()
                    ):
                        possible_moves.append([x, square_from_y - 1])
                except IndexError:
                    continue
        elif color == "black" and square_from_y == 1:
            if self._current_board[square_from_y + 2][square_from_x] == " ":
                possible_moves.append([square_from_x, square_from_y + 2])
            if self._current_board[square_from_y + 1][square_from_x] == " ":
                possible_moves.append([square_from_x, square_from_y + 1])
                for x in range(square_from_x - 1, square_from_x + 2, 2):
                    try:

                        if (
                            self._current_board[square_from_y + 1][x] != " "
                            and self._current_board[square_from_y + 1][x].isupper()
                        ):
                            possible_moves.append([x, square_from_y + 1])
                    except IndexError:
                        continue
        elif color == "black":
            if self._current_board[square_from_y + 1][square_from_x] == " ":
                possible_moves.append([square_from_x, square_from_y + 1])
            for x in range(square_from_x - 1, square_from_x + 2, 2):
                try:
                    if (
                        self._current_board[square_from_y + 1][x] != " "
                        and self._current_board[square_from_y + 1][x].isupper()
                    ):
                        possible_moves.append([x, square_from_y + 1])
                except IndexError:
                    continue

        if [square_to_x, square_to_y] in possible_moves:
            # print(f"{possible_moves}")
            return True
        else:
            # print(f"{possible_moves}")
            # print(f"move not in possible moves")
            return False

    def rook_possible_moves(
        self, square_from_x, square_from_y, square_to_x, square_to_y
    ):
        direction = 0
        if square_from_x != square_to_x and square_from_y != square_to_y:
            # print("square from x does not equal square to x")
            return False
        else:
            if square_from_x == square_to_x:
                if square_to_y > square_from_y:
                    direction = 1
                else:
                    direction = -1
                for y_dir in range(square_from_y + direction, square_to_y, direction):
                    if self._current_board[y_dir][square_from_x] != " ":
                        return False
            else:
                if square_to_x > square_from_x:
                    direction = 1
                else:
                    direction = -1
                for x_dir in range(square_from_x + direction, square_to_x, direction):
                    if self._current_board[square_from_y][x_dir] != " ":
                        return False

            return True

    def knight_possible_moves(
        self, square_from_x, square_from_y, square_to_x, square_to_y
    ):
        possible_moves = []

        possible_moves.append([square_from_x - 2, square_from_y - 1])
        possible_moves.append([square_from_x - 2, square_from_y + 1])

        possible_moves.append([square_from_x - 1, square_from_y - 2])
        possible_moves.append([square_from_x - 1, square_from_y + 2])

        possible_moves.append([square_from_x + 1, square_from_y - 2])
        possible_moves.append([square_from_x + 1, square_from_y + 2])

        possible_moves.append([square_from_x + 2, square_from_y - 1])
        possible_moves.append([square_from_x + 2, square_from_y + 1])

        if [square_to_x, square_to_y] in possible_moves:
            return True
        else:
            return False

    def bishop_possible_moves(
        self, square_from_x, square_from_y, square_to_x, square_to_y
    ):
        if abs(square_from_y - square_to_y) != abs(square_from_x - square_to_x):
            print("abs dont equal")
            return False
        # if square_from_x + square_from_y == square_to_x + square_to_y:
        #     for x in range(square_from_x, square_to_x):
        #         for y in range(square_from_y, square_to_y):
        #             if x + y == square_from_x + square_from_y:
        #                 if self._current_board[y][x] != " ":
        #                     return False
        #         return True
        # elif square_from_x - square_from_y == square_to_x - square_to_y:
        #     for x in range(square_from_x, square_to_x):
        #         for y in range(square_from_y, square_to_y):
        #             if x - y == square_from_x - square_from_y:
        #                 if self._current_board[y][x] != " ":
        #                     return False
        #         return True

        # 4 cases- maybe we check every square before the move to
        # C1 top right: e.g. f4 - f5
        if square_to_x > square_from_x and square_from_y > square_to_y:
            # print("top right situation")
            temp_loop_y = square_from_y - 1
            temp_loop_x = square_from_x + 1
            if (
                self._current_board[temp_loop_y][temp_loop_x].islower()
                and self._current_board[square_from_y][square_from_x].isupper()
            ):
                return True
            elif (
                self._current_board[temp_loop_y][temp_loop_x].isupper()
                and self._current_board[square_from_y][square_from_x].islower()
            ):
                return True
            else:
                while temp_loop_x != square_to_x and temp_loop_y != square_to_y:
                    if self._current_board[temp_loop_y][temp_loop_x] != " ":
                        # print("looped, found not possible")
                        return False
                    print(f"testing {temp_loop_x}, {temp_loop_y}")
                    temp_loop_x += 1
                    temp_loop_y -= 1
                return True
        # C2 bottom left
        elif square_to_x < square_from_x and square_to_y > square_from_y:
            temp_loop_y = square_from_y + 1
            temp_loop_x = square_from_x - 1
            if (
                self._current_board[temp_loop_y][temp_loop_x].islower()
                and self._current_board[square_from_y][square_from_x].isupper()
            ):
                return True
            elif (
                self._current_board[temp_loop_y][temp_loop_x].isupper()
                and self._current_board[square_from_y][square_from_x].islower()
            ):
                return True
            else:
                while square_from_x != square_to_x and square_from_y != square_to_y:
                    if self._current_board[temp_loop_y][temp_loop_x] != " ":
                        return False
                    square_from_x -= 1
                    square_from_y += 1
                return True
        # C3 Top Left
        elif square_to_x < square_from_x and square_from_y > square_to_y:
            print(f"top left case")
            temp_loop_y = square_from_y - 1
            temp_loop_x = square_from_x - 1
            if (
                self._current_board[temp_loop_y][temp_loop_x].islower()
                and self._current_board[square_from_y][square_from_x].isupper()
            ):
                return True
            elif (
                self._current_board[temp_loop_y][temp_loop_x].isupper()
                and self._current_board[square_from_y][square_from_x].islower()
            ):
                return True
            else:
                while square_from_x != square_to_x and square_from_y != square_to_y:
                    print("beginning loop")
                    if self._current_board[temp_loop_y][temp_loop_x] != " ":
                        return False
                    print(f"testing {temp_loop_x}, {temp_loop_y}")
                    square_from_x -= 1
                    square_from_y -= 1
                return True
        # C4 bottom right
        elif square_to_x > square_from_x and square_from_y < square_to_y:
            temp_loop_y = square_from_y + 1
            temp_loop_x = square_from_x + 1
            if (
                self._current_board[temp_loop_y][temp_loop_x].islower()
                and self._current_board[square_from_y][square_from_x].isupper()
            ):
                return True
            elif (
                self._current_board[temp_loop_y][temp_loop_x].isupper()
                and self._current_board[square_from_y][square_from_x].islower()
            ):
                return True
            else:
                while square_from_x != square_to_x and square_from_y != square_to_y:
                    if self._current_board[temp_loop_y][temp_loop_x] != " ":
                        return False
                    square_from_x += 1
                    square_from_y += 1
                return True

    def queen_possible_moves(
        self, square_from_x, square_from_y, square_to_x, square_to_y
    ):
        if self.bishop_possible_moves(
            square_from_x, square_from_y, square_to_x, square_to_y
        ) or self.rook_possible_moves(
            square_from_x, square_from_y, square_to_x, square_to_y
        ):
            return True
        else:
            return False

    def king_possible_moves(
        self, square_from_x, square_from_y, square_to_x, square_to_y
    ):
        list_of_possible_moves = []

        for i in range(square_from_x - 1, square_from_x + 2, 1):
            for j in range(square_from_y - 1, square_from_y + 2, 1):
                print(f"{i}, {j}")
                list_of_possible_moves.append([i, j])

        # Checking win condition of moving to a winning square
        if [square_to_x, square_to_y] in self._winning_squares and [
            square_to_x,
            square_to_y,
        ] in list_of_possible_moves:
            # White won
            if self._whose_turn == 0:
                # print("CONGRATULATIONS! White has won the game")
                return True
            # Black won
            elif self._whose_turn == 1:
                # print("CONGRATULATIONS! Black has won the game")
                return True
        if [square_to_x, square_to_y] in list_of_possible_moves:
            return True
        else:
            # print("move not in list of moves ")
            return False


class Player:
    def __init__(self, color):
        self._color = color

    def get_player_color(self):
        return self._color
