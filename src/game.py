from chess import BaseBoard

from src.colors_ansi import YELLOW, RESET
from src.evaluator import evaluate_game

import logging
logger = logging.getLogger(__name__)

class Game:
    def __init__(self, game):
        self.game = game
        self.final_position = ""
        self.num_of_pieces = 0
        self.final_position_winning_side = 0 # White winning

    def get_game_id(self):
        return self.game.headers["Site"]

    def get_final_position_winning_side(self):
        return self.final_position_winning_side

    def get_final_position(self):
        if self.final_position == "":
            board = self.game.board()

            for move in self.game.mainline_moves():
                board.push(move)

            self.final_position = board.fen()

        return self.final_position

    def did_it_end_as_drawn(self):
        logger.info(f"{YELLOW}Result: " + self.game.headers["Result"] + RESET)
        return self.game.headers["Result"] == "1/2-1/2"

    def did_it_end_as_checkmate(self):
        board = self.game.board()

        for move in self.game.mainline_moves():
            board.push(move)

        self.final_position = board.fen()

        is_checkmate = board.is_checkmate()

        logger.info(f"{YELLOW}Atingido posição final: " + self.final_position + RESET)
        logger.info(f"{YELLOW}Posição de checkmate: " + str(is_checkmate) + RESET)

        return is_checkmate

    def amount_of_pieces_in_the_final_position(self):
        if self.num_of_pieces == 0:
            board = BaseBoard(self.get_final_position().split(" ")[0])

            for i in range(64):
                if board.piece_at(i) is not None:
                    self.num_of_pieces += 1

            logger.info(f"{YELLOW}Peças na posição final: " + str(self.num_of_pieces) + RESET)

        return self.num_of_pieces

    def is_valid(self):
        if self.did_it_end_as_drawn():
            return False
        if self.did_it_end_as_checkmate():
            return False
        if self.amount_of_pieces_in_the_final_position() > 15:
            return False
        if self.amount_of_pieces_in_the_final_position() < 9:
            return False

        evaluation = evaluate_game(self.get_final_position())

        if evaluation["type"] == "mate":
            return False

        if evaluation["type"] == "cp":
            if abs(evaluation["value"]) < 450:
                return False
            if abs(evaluation["value"]) > 700:
                return False

        if evaluation["value"] < 0:
            self.final_position_winning_side = 1 # Black winning

        return True