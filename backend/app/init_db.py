import sqlite3
from pathlib import Path

database_file = "milma_booth.db"

conn = sqlite3.connect(database_file)

schema_path = Path(__file__).parent.parent.parent / "database" / "schema.sql"

with open(schema_path, "r", encoding="utf-8") as f:
    conn.executescript(f.read())

conn.commit()
conn.close()

print("Database created successfully.")