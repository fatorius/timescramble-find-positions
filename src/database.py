import psycopg2

import logging
import os
from dotenv import load_dotenv

from src.colors_ansi import BLUE, RESET

load_dotenv()

logger = logging.getLogger(__name__)

conn = psycopg2.connect(
    host=os.getenv("DB_HOST"),
    port=os.getenv("DB_PORT"),
    database=os.getenv("DB_NAME"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD")
)

def insert_position(fen, game_id, winning_side):

    logger.info(f"{BLUE}Inserindo logo na base: " + game_id + RESET)

    cur = conn.cursor()

    cur.execute(
        """
        INSERT INTO positions (fen, game_id, winning_side)
        VALUES (%s, %s, %s)
        ON CONFLICT (game_id) DO NOTHING
        """,
        (fen, game_id, winning_side)
    )

    conn.commit()
    cur.close()