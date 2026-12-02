class TicTacToeException(Exception):
    def __init__(self, message):
        self.message = message
        super().__init__(message)


class Board:
    valid_moves = [
        "upper left",
        "upper center",
        "upper right",
        "middle left",
        "center",
        "middle right",
        "lower left",
        "lower center",
        "lower right"
    ]

    def __init__(self):
        self.board_array = [
            [" ", " ", " "],
            [" ", " ", " "],
            [" ", " ", " "],
        ]
        self.turn = "X"
        self.last_move = None

    def __str__(self):
        lines = []
        lines.append(f" {self.board_array[0][0]} | {self.board_array[0][1]} | {self.board_array[0][2]} \n")
        lines.append("-----------\n")
        lines.append(f" {self.board_array[1][0]} | {self.board_array[1][1]} | {self.board_array[1][2]} \n")
        lines.append("-----------\n")
        lines.append(f" {self.board_array[2][0]} | {self.board_array[2][1]} | {self.board_array[2][2]} \n")
        return "".join(lines)

    def move(self, move_string):
        if move_string not in Board.valid_moves:
            raise TicTacToeException("That's not a valid move.")

        move_index = Board.valid_moves.index(move_string)
        row, column = divmod(move_index, 3)

        if self.board_array[row][column] != " ":
            raise TicTacToeException("That spot is taken.")

        self.board_array[row][column] = self.turn
        self.last_move = (row, column)

        if self.turn == "X":
            self.turn = "O"
        else:
            self.turn = "X"

    def whats_next(self):
        for row in self.board_array:
            if row[0] != " " and row[0] == row[1] == row[2]:
                return (True, f"{row[0]} wins!")

        for column in range(3):
            if self.board_array[0][column] != " " and self.board_array[0][column] == self.board_array[1][column] == self.board_array[2][column]:
                return (True, f"{self.board_array[0][column]} wins!")

        if all(cell != " " for row in self.board_array for cell in row):
                    return (True, "Cat's Game.")


        if self.board_array[1][1] != " ":
            if self.board_array[0][0] == self.board_array[1][1] == self.board_array[2][2]:
                return (True, f"{self.board_array[1][1]} wins!")
            if self.board_array[0][2] == self.board_array[1][1] == self.board_array[2][0]:
                return (True, f"{self.board_array[1][1]} wins!")

        if self.turn == "X":
            return (False, "X's turn.")
        return (False, "O's turn.")


board = Board()
game_over = False

while not game_over:
    print(board)
    move = input(f"{board.turn}'s turn. Enter your move: ")
    try:
        board.move(move)
    except TicTacToeException as error:
        print(error.message)
        continue

    game_over, message = board.whats_next()
    if game_over:
        print(board)
        print(message)
        break