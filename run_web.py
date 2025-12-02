from src.expense_tracker.web import create_app

app = create_app()

if __name__ == '__main__':
    # debug True for development; turn off in production
    app.run(host='127.0.0.1', port=5000, debug=True)
