from .db import ExpenseDB
import os


def export_to_csv(dest_path: str, db_path: str = None):
    db = ExpenseDB(db_path=db_path)
    db.export_csv(dest_path)
    db.close()
    return os.path.abspath(dest_path)
