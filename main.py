from src.explorer import Explorer
import logging

logging.basicConfig( level=logging.INFO, format="%(asctime)s [%(levelname)s] %(name)s: %(message)s", handlers=[ logging.StreamHandler() ] )

pgn = open("positions/lichess_db_standard_rated_2013-01.pgn")

explorer = Explorer(pgn)
explorer.explore()
