import argparse
from .db import ExpenseDB
from .models import Expense
from tabulate import tabulate
from datetime import datetime
import sys


def parse_args(argv=None):
    p = argparse.ArgumentParser(prog="expense-tracker")
    sub = p.add_subparsers(dest="cmd")

    init = sub.add_parser("init", help="Initialize the database")

    add = sub.add_parser("add", help="Add an expense")
    add.add_argument("--amount", type=float, required=True)
    add.add_argument("--category", required=True)
    add.add_argument("--date", default=datetime.now().date().isoformat())
    add.add_argument("--desc", default="")
    add.add_argument("--payment", default="")
    add.add_argument("--tags", default="")

    lst = sub.add_parser("list", help="List expenses")
    lst.add_argument("--limit", type=int, default=100)
    lst.add_argument("--offset", type=int, default=0)

    summary = sub.add_parser("summary", help="Show summary")
    summary.add_argument("--by", choices=["month", "category"], default="month")

    exp = sub.add_parser("export", help="Export CSV")
    exp.add_argument("--path", required=True)

    return p.parse_args(argv)


def run(argv=None):
    args = parse_args(argv)
    db = ExpenseDB()
    if args.cmd == "init":
        db.init_db()
        print("Database initialized at:", db.db_path)
        db.close()
        return

    if args.cmd == "add":
        try:
            e = Expense(id=None, date=args.date, amount=args.amount, category=args.category, description=args.desc, payment_method=args.payment, tags=args.tags)
        except ValueError as ex:
            print("Error:", ex)
            sys.exit(1)
        db.init_db()
        eid = db.add_expense(e)
        print(f"Added expense id={eid}")
        db.close()
        return

    if args.cmd == "list":
        db.init_db()
        rows = db.list_expenses(limit=args.limit, offset=args.offset)
        table = [[r.id, r.date, r.amount, r.category, r.description] for r in rows]
        print(tabulate(table, headers=["id", "date", "amount", "category", "description"]))
        db.close()
        return

    if args.cmd == "summary":
        db.init_db()
        if args.by == "month":
            rows = db.summary_by_month()
            print(tabulate(rows, headers=["month", "total"]))
        else:
            rows = db.summary_by_category()
            print(tabulate(rows, headers=["category", "total"]))
        db.close()
        return

    if args.cmd == "export":
        db.init_db()
        db.export_csv(args.path)
        print("Exported to:", args.path)
        db.close()
        return

    print("No command given. Use --help for usage.")
    db.close()
