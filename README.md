# Personal Expense Tracker

A small Python project that reads transaction records from a CSV file and generates a clear expense summary in the terminal.

## Features

- Loads transactions from CSV
- Calculates total expenses
- Groups expenses by category
- Finds the largest transaction
- Includes automated unit tests
- Uses only the Python standard library

## Project Structure

```text
test2/
|-- data/
|   `-- transactions.csv
|-- src/
|   `-- expense_tracker.py
|-- tests/
|   `-- test_expense_tracker.py
|-- .gitignore
`-- README.md
```

## Run

```bash
python src/expense_tracker.py
```

## Run Tests

```bash
python -m unittest discover tests
```

## Purpose

This project demonstrates CSV processing, functions, dictionaries, aggregation, formatted terminal output, and unit testing in Python.
