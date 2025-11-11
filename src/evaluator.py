from src.colors_ansi import GREEN, RESET
from src.stockfish_singleton import get_stockfish_instance

import logging
logger = logging.getLogger(__name__)

def evaluate_game(fen):
    stockfish_instance = get_stockfish_instance()

    logger.info(f"{GREEN}Analizando jogo " + fen + RESET)
    stockfish_instance.set_fen_position(fen)
    stockfish_instance._put(f"{GREEN}go movetime 1000" + RESET)

    evaluation = stockfish_instance.get_evaluation()

    logger.info(f"{GREEN}Avaliação: " + str(evaluation) + RESET)

    return evaluation

