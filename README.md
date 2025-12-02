Expense Tracker (Advanced Version)

Overview
- Pure Python expense tracker using SQLite for storage.
- CLI-based with commands to add/list/summary/export expenses.

Setup (PowerShell)
1. Create a virtual environment and activate it:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

2. Install dependencies:

```powershell
pip install -r requirements.txt
```

Usage
- Initialize DB (first run):

```powershell
python -m src.expense_tracker.main init
```

- Add an expense:

```powershell
python -m src.expense_tracker.main add --amount 12.50 --category Food --date 2025-12-01 --desc "Lunch"
```

- List expenses:

```powershell
python -m src.expense_tracker.main list --limit 20
```

- Monthly summary:

```powershell
python -m src.expense_tracker.main summary --by month
```

- Export CSV:

```powershell
python -m src.expense_tracker.main export --path expenses.csv
```

Project structure
- `src/expense_tracker/` — package with core modules
- `data/` — SQLite DB will be stored here

Optional
- Install `matplotlib` to enable charting from the CLI.

If you want, I can run the setup commands for you, or create a sample dataset to try.  
