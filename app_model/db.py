from pathlib import Path
import sqlite3

DB_PATH = Path(__file__).resolve().parent.parent / "DATA" / "app.db"

def connect_db(db_path=DB_PATH):
    """Connect to the SQLite database."""

    if not Path(db_path).is_file():
        raise FileNotFoundError(f"Database not found: {db_path}")

    conn = sqlite3.connect(db_path)
    return conn