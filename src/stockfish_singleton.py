from stockfish import Stockfish

import os
from dotenv import load_dotenv

load_dotenv()

stockfish = Stockfish(os.getenv("STOCKFISH_BINARY"))

def get_stockfish_instance():
    return stockfish