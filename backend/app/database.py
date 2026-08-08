from pathlib import Path
import sqlite3

DATABASE_NAME = Path(__file__).parent.parent / "milma_booth.db"

def get_connection():
    conn = sqlite3.connect(DATABASE_NAME)
    conn.row_factory = sqlite3.Row
    return conn