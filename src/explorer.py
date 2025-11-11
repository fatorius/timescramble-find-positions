import chess.pgn

from src.colors_ansi import RED, RESET
from src.database import insert_position
from src.game import Game

import logging
logger = logging.getLogger(__name__)

class Explorer:
    def __init__(self, pgn):
        self.pgn = pgn
        self.games_analyzed = 0

    def explore(self):
        while True:
            self.games_analyzed += 1

            offset = self.pgn.tell()

            headers = chess.pgn.read_headers(self.pgn)
            if headers is None:
                break

            self.pgn.seek(offset)

            game = Game(chess.pgn.read_game(self.pgn))

            logger.info(f"{RED}Analizando jogo " + str(self.games_analyzed) + RESET)

            if game.is_valid():
                logger.info(f"{RED}Posição válida encontrada: " + game.get_final_position() + RESET)

                insert_position(game.get_final_position(), game.get_game_id(), game.get_final_position_winning_side())