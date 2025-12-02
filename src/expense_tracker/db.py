import sqlite3
from typing import List, Optional, Tuple
from datetime import datetime
from .models import Expense
import csv
import os

DB_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), "..", "data", "expenses.db")
# Normalize path: two levels up -> project root, then data
DB_PATH = os.path.normpath(os.path.join(os.path.dirname(__file__), "..", "..", "data", "expenses.db"))

class ExpenseDB:
    def __init__(self, db_path: Optional[str] = None):
        self.db_path = db_path or DB_PATH
        os.makedirs(os.path.dirname(self.db_path), exist_ok=True)
        self.conn = sqlite3.connect(self.db_path)
        self.conn.row_factory = sqlite3.Row

    def init_db(self):
        cur = self.conn.cursor()
        cur.execute(
            """
            CREATE TABLE IF NOT EXISTS expenses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                date TEXT NOT NULL,
                amount REAL NOT NULL,
                category TEXT NOT NULL,
                description TEXT,
                payment_method TEXT,
                tags TEXT
            )
            """
        )
        self.conn.commit()

    def add_expense(self, expense: Expense) -> int:
        cur = self.conn.cursor()
        cur.execute(
            "INSERT INTO expenses (date, amount, category, description, payment_method, tags) VALUES (?, ?, ?, ?, ?, ?)",
            (expense.date, expense.amount, expense.category, expense.description, expense.payment_method, expense.tags),
        )
        self.conn.commit()
        return cur.lastrowid

    def list_expenses(self, limit: int = 100, offset: int = 0) -> List[Expense]:
        cur = self.conn.cursor()
        cur.execute("SELECT * FROM expenses ORDER BY date DESC, id DESC LIMIT ? OFFSET ?", (limit, offset))
        rows = cur.fetchall()
        return [Expense(id=r["id"], date=r["date"], amount=r["amount"], category=r["category"], description=r["description"] or "", payment_method=r["payment_method"] or "", tags=r["tags"] or "") for r in rows]

    def summary_by_month(self) -> List[Tuple[str, float]]:
        cur = self.conn.cursor()
        cur.execute("SELECT substr(date, 1, 7) as month, SUM(amount) as total FROM expenses GROUP BY month ORDER BY month DESC")
        return [(r["month"], r["total"]) for r in cur.fetchall()]

    def summary_by_category(self) -> List[Tuple[str, float]]:
        cur = self.conn.cursor()
        cur.execute("SELECT category, SUM(amount) as total FROM expenses GROUP BY category ORDER BY total DESC")
        return [(r["category"], r["total"]) for r in cur.fetchall()]

    def export_csv(self, path: str):
        cur = self.conn.cursor()
        cur.execute("SELECT * FROM expenses ORDER BY date DESC")
        rows = cur.fetchall()
        with open(path, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["id", "date", "amount", "category", "description", "payment_method", "tags"])
            for r in rows:
                writer.writerow([r["id"], r["date"], r["amount"], r["category"], r["description"], r["payment_method"], r["tags"]])

    def close(self):
        self.conn.close()
