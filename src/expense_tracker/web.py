from flask import Flask, render_template, request, redirect, url_for, send_file, flash, g
from .db import ExpenseDB
from .models import Expense
from datetime import datetime
import io
import csv


def create_app(db_path: str = None):
    app = Flask(__name__, template_folder="templates", static_folder="static")
    app.secret_key = "dev-secret-key"  # override with env var in production

    # Initialize db once to create tables
    db_init = ExpenseDB(db_path=db_path)
    db_init.init_db()
    db_init.close()

    # Create a new connection for each request
    def get_db():
        if 'db' not in g:
            g.db = ExpenseDB(db_path=db_path)
        return g.db

    @app.teardown_appcontext
    def close_db(error):
        db = g.pop('db', None)
        if db is not None:
            db.close()

    @app.route("/")
    def index():
        db = get_db()
        rows = db.list_expenses(limit=500)
        return render_template("index.html", expenses=rows)

    @app.route("/add", methods=["GET", "POST"])
    def add():
        if request.method == "POST":
            try:
                db = get_db()
                date = request.form.get("date") or datetime.now().date().isoformat()
                amount = float(request.form.get("amount") or 0)
                category = request.form.get("category") or "Misc"
                desc = request.form.get("description") or ""
                payment = request.form.get("payment_method") or ""
                tags = request.form.get("tags") or ""
                e = Expense(id=None, date=date, amount=amount, category=category, description=desc, payment_method=payment, tags=tags)
                eid = db.add_expense(e)
                flash(f"Added expense id={eid}", "success")
                return redirect(url_for("index"))
            except Exception as ex:
                flash(str(ex), "danger")
        return render_template("add.html", today=datetime.now().date().isoformat())

    @app.route("/summary")
    def summary():
        db = get_db()
        by = request.args.get("by", "month")
        if by == "category":
            rows = db.summary_by_category()
            title = "By Category"
        else:
            rows = db.summary_by_month()
            title = "By Month"
        return render_template("summary.html", rows=rows, title=title)

    @app.route("/export")
    def export():
        db = get_db()
        si = io.StringIO()
        writer = csv.writer(si)
        writer.writerow(["id", "date", "amount", "category", "description", "payment_method", "tags"])
        for r in db.list_expenses(limit=10000):
            writer.writerow([r.id, r.date, r.amount, r.category, r.description, r.payment_method, r.tags])
        mem = io.BytesIO()
        mem.write(si.getvalue().encode("utf-8"))
        mem.seek(0)
        return send_file(mem, mimetype="text/csv", as_attachment=True, download_name="expenses.csv")

    @app.route("/health")
    def health():
        return "ok"

    return app
