# Expense Tracker

A command-line program to record and review personal expenses, written in Python.

## Features
- Add expenses with a category, amount and date
- Data is saved to a JSON file and loaded when the program starts
- View all expenses, the overall total, and totals by category
- Input validation: the program keeps asking until the amount is a valid number
- Handles a missing or empty data file without crashing

## How to run
1. Install Python 3.10 or newer (the program uses `match`).
2. Run:
   python expense_tracker.py

## What I learned
- Using a `while` loop with `try/except` to repeat a question until the input is valid
- Building a menu with `match` and keeping it running in a loop
- Saving and loading a list of dictionaries with the `json` module
- Handling `FileNotFoundError` and `JSONDecodeError` when loading data
- Using a dictionary and `dict.get()` to calculate totals per category
- Using `with open(...)` for file handling
- Passing data into functions as parameters instead of using global variables

## Future improvements
- Edit and delete expenses
- Filter expenses by date or month
- Validate the date format