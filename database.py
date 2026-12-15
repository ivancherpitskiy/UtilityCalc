import sqlite3
from pathlib import Path

class DatabaseManager:
    def __init__(self, db_path: str = "utilitycalc.db"):
        self.db_path = Path(db_path)
        self.conn = sqlite3.connect(self.db_path)
        self.init_schema()

    def init_schema(self) -> None:
        cur = self.conn.cursor()
        cur.executescript("""
            CREATE TABLE IF NOT EXISTS services (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT UNIQUE NOT NULL,
                unit TEXT NOT NULL,
                is_two_zone INTEGER DEFAULT 0,
                fixed_fee REAL DEFAULT 0.0
            );
            CREATE TABLE IF NOT EXISTS invoices (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                year INTEGER NOT NULL,
                month INTEGER NOT NULL,
                total_amount REAL NOT NULL,
                UNIQUE(year, month)
            );
        """)
        self.conn.commit()

    def save_invoice(self, year: int, month: int, total_amount: float) -> int:
        cur = self.conn.cursor()
        cur.execute(
            "INSERT OR REPLACE INTO invoices (year, month, total_amount) VALUES (?, ?, ?)",
            (year, month, total_amount),
        )
        self.conn.commit()
        return cur.lastrowid

    def close(self) -> None:
        self.conn.close()