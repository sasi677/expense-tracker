# Expense Tracker

Track daily expenses from the **command line** or a **web page**. Python + Flask.

## Web app
```bash
pip install -r requirements.txt
python app.py
```
Open http://127.0.0.1:5000 in your browser.

## Command line

## Usage
```bash
python main.py add 250 food --note "lunch"
python main.py add 1200 travel --date 2026-12-01
python main.py list
python main.py list --category food --month 2026-12
python main.py summary --month 2026-12
python main.py delete 2
```

## Files
- `app.py` – Flask web server (API + page)
- `templates/index.html` – the front end (HTML, CSS, JavaScript)
- `main.py` – command-line interface (argparse)
- `tracker.py` – business logic (add, delete, filter, summary)
- `storage.py` – saves data to `expenses.json`
- `test_tracker.py` – automated tests (`pip install pytest && pytest`)

## Concepts demonstrated
REST API, fetch() from JavaScript, HTML/CSS front end, file handling, JSON, functions & modules, argparse, dictionaries/list comprehensions, input validation, exception handling, unit testing.
