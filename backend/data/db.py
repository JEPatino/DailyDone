import os
import psycopg
from psycopg.rows import dict_row
from dotenv import load_dotenv

load_dotenv()
DB_URL = os.environ["DB_URL"]

def get_connection():
    with psycopg.connect(DB_URL, row_factory=dict_row) as connection:
        yield connection
