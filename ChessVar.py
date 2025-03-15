# Author: Marko Al-Hamadani
# GitHub username: MarkoSOE
# Date: 13/03/2025
# Description: Chess game - "King of the Hills" variant


class ChessVar:
    """
    Represents a chess chess board and its pieces.
    """

    def __init__(self):
        """
        Creates a ChessVar object and initializes two players,
        defines the winning squares, the current game state, and
        keeps track of whose turn it is
        """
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
        self._white_player = Player("white")
        self._black_player = Player("black")
        self._winning_squares = [[3, 4], [4, 4], [3, 5], [4, 5]]
        self._game_state = "UNFINISHED"
        self._whose_turn = 0

    def set_game_state(self, state):
        """Changes the state of the game depending on the situation"""
        self._game_state = state
        pass

    def get_game_state(self):
        """Returns the state of the game"""
        return self._game_state

    def get_board(self):
        """Returns the game board"""
        return self._current_board

    def make_move(self, square_moved_from, square_moved_to):
        """
        Takes two coordinates as input and determines if it's possible
        for the piece that's located on square_moved_from to be moved to
        square_moved_to in a chess legal way
        """
        square_to_x = ord(square_moved_to[0]) - ord("a")
        square_from_x = ord(square_moved_from[0]) - ord("a")
        square_to_y = 8 - int(square_moved_to[1])
        square_from_y = 8 - int(square_moved_from[1])

        piece_being_moved = self._current_board[square_from_y][square_from_x]
        print(f"Piece being moved: {piece_being_moved}")

        piece_color = "black" if piece_being_moved.islower() else "white"
        print(f"Piece color: {piece_color}")

        if self._whose_turn == 0 and piece_being_moved.islower():
            return False
        elif self._whose_turn == 1 and piece_being_moved.isupper():
            return False

        if self.is_valid_move(
            piece_being_moved, piece_color, square_moved_from, square_moved_to
        ):
            self._current_board[square_to_y][square_to_x] = piece_being_moved
            self._current_board[square_from_y][square_from_x] = " "

            if (
                self._current_board[square_to_y][square_to_x] == "k"
                and self._whose_turn == 0
            ):
                print(
                    "CONGRATULATIONS! White king has captured Black king. White has won"
                )
                self.set_game_state("WHITE_WON")
                return True

            elif (
                self._current_board[square_to_y][square_to_x] == "K"
                and self._whose_turn == 1
            ):
                print(
                    "CONGRATULATIONS! Black king has captured White king. Black has won"
                )
                self.set_game_state("BLACK_WON")
                return True

            self._whose_turn = 1 - self._whose_turn
            return True
        else:
            return False

    def is_valid_move(self, piece, color, square_move_from, square_move_to):
        """
        Takes as parameters - a chess piece, the color of the piece, the square
        it is being moved from and the square it is being moved to. The method
        returns True if the move is considered valid, and False otherwise.
        """
        square_to_x = ord(square_move_to[0]) - ord("a")
        square_from_x = ord(square_move_from[0]) - ord("a")
        square_to_y = 8 - int(square_move_to[1])
        square_from_y = 8 - int(square_move_from[1])

        if square_from_x > 8 or square_from_x < 0:
            return False
        if square_from_y > 8 or square_from_y < 0:
            return False
        if square_to_x > 8 or square_to_x < 0:
            return False
        if square_to_y > 8 or square_to_y < 0:
            return False

        if self._current_board[square_from_y][square_from_x].upper() != piece.upper():
            return False

        if self._current_board[square_to_y][square_to_x] != " ":
            if (
                color == "white"
                and self._current_board[square_to_y][square_to_x].isupper()
            ) or (
                color == "black"
                and self._current_board[square_to_y][square_to_x].islower()
            ):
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
            return False

    def pawn_possible_moves(
        self, color, square_from_x, square_from_y, square_to_x, square_to_y
    ):
        """
        Determines if a pawn move is considered valid. Takes as parameters -
        the piece color, x and y coordinates from the initial position to the
        provided destination. Returns True if the move is considered legal,
        False otherwise.
        """
        possible_moves = []
        if color == "white" and square_from_y == 6:
            if self._current_board[square_from_y - 2][square_from_x] == " ":
                possible_moves.append([square_from_x, square_from_y - 2])
            if self._current_board[square_from_y - 1][square_from_x] == " ":
                possible_moves.append([square_from_x, square_from_y - 1])
            for x in range(square_from_x - 1, square_from_x + 2, 2):
                try:

                    if (
                        self._current_board[square_from_y - 1][x] != " "
                        and self._current_board[square_from_y - 1][x].islower()
                    ):
                        possible_moves.append([x, square_from_y - 1])
                except IndexError:
                    continue
        elif color == "white":
            if self._current_board[square_from_y - 1][square_from_x] == " ":
                possible_moves.append([square_from_x, square_from_y - 1])
            for x in range(square_from_x - 1, square_from_x + 2, 2):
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
            return True
        else:
            return False

    def rook_possible_moves(
        self, square_from_x, square_from_y, square_to_x, square_to_y
    ):
        """
        Determines if a rook move is considered valid. Takes as parameters -
        x and y coordinates from the initial position to the
        provided destination. Returns True if the move is considered legal,
        False otherwise.
        """
        direction = 0
        if square_from_x != square_to_x and square_from_y != square_to_y:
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
        """
        Determines if a knight move is considered valid. Takes as parameters -
        x and y coordinates from the initial position to the
        provided destination. Returns True if the move is considered legal,
        False otherwise.
        """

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
        """
        Determines if a bishop move is considered valid. Takes as parameters -
        x and y coordinates from the initial position to the
        provided destination. Returns True if the move is considered legal,
        False otherwise.
        """
        if abs(square_from_y - square_to_y) != abs(square_from_x - square_to_x):
            return False
        if square_to_x > square_from_x and square_from_y > square_to_y:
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
                        return False
                    temp_loop_x += 1
                    temp_loop_y -= 1
                return True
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
        elif square_to_x < square_from_x and square_from_y > square_to_y:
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
                    if self._current_board[temp_loop_y][temp_loop_x] != " ":
                        return False
                    square_from_x -= 1
                    square_from_y -= 1
                return True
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
        """
        Determines if a queen move is considered valid. Takes as parameters -
        x and y coordinates from the initial position to the
        provided destination. Returns True if the move is considered legal,
        False otherwise.
        """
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
        """
        Determines if a king move is considered valid. Takes as parameters -
        x and y coordinates from the initial position to the
        provided destination. Returns True if the move is considered legal,
        False otherwise.
        """
        list_of_possible_moves = []

        for i in range(square_from_x - 1, square_from_x + 2, 1):
            for j in range(square_from_y - 1, square_from_y + 2, 1):
                list_of_possible_moves.append([i, j])

        if [square_to_x, square_to_y] in self._winning_squares and [
            square_to_x,
            square_to_y,
        ] in list_of_possible_moves:
            if self._whose_turn == 0:
                print("CONGRATULATIONS! White has won the game")
                self.set_game_state("WHITE_WON")
                return True
            elif self._whose_turn == 1:
                print("CONGRATULATIONS! Black has won the game")
                self.set_game_state("BLACK_WON")
                return True
        if [square_to_x, square_to_y] in list_of_possible_moves:
            return True
        else:
            return False


class Player:
    """
    Represents a chess player
    """

    def __init__(self, color):
        """
        Creates a Player object, taking as parameter
        color, and initializing that as a data member
        """
        self._color = color

    def get_player_color(self):
        """
        returns the color of the player
        """
        return self._color
