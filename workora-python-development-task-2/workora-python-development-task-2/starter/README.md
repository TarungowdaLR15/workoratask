# Expense Tracker

A menu-driven expense tracker that saves every expense to a CSV file, shows totals by category and by month, and imports a messy file while reporting every row it skips and why.

**Built for:** Workora Python Development, Task 2 (Expense Tracker with CSV Files)

![The expense tracker totals](screenshot.png)

## What it does

- Adds an expense (date, category, amount, note) and saves it to expenses.csv with the csv module
- Loads the file at start-up, so earlier expenses are kept
- Shows totals by category and by month, with each one's share
- Reads amounts such as Rs 1,580 and dates in three formats
- Fixes misspelt categories such as Fod and Travl
- Imports a messy file, skips bad rows and copies, and reports how many were skipped and why

## Run it

1. Install Python 3.10 or newer.
2. Import the practice file: `python tracker.py --import data/python_expenses_messy_v1.csv`.
3. See the totals: `python tracker.py --totals`.
4. Use the menu to add your own expenses: `python tracker.py`.
5. Run the checks: `python check.py`.

## How I checked it

- `python check.py` runs all 15 automated checks for parsing, saving/loading, totals and importing.
- I also ran the interactive menu, the import command and the totals command by hand.

## Screenshots

### Menu

![Expense tracker menu](screenshot-menu.png)

The menu loads the saved CSV and provides add, list, totals and import options.

### Totals

![Expense tracker totals](screenshot.png)

The totals show category and monthly spending for all 217 imported expenses.

## Sample data

`expenses.csv` contains the 217 valid rows imported from `data/python_expenses_messy_v1.csv`.

The import keeps 217 of 237 source rows. It skips 20 rows: 11 with blank amounts and
5 with `N/A` amounts, plus 4 copies of earlier rows. Copy rows are on lines 18, 27,
105 and 196. Re-importing the same data adds no rows because all 217 valid entries
and the 4 copy rows are already recognised as existing.

## What this project taught me

This project introduced CSV reading and writing, data cleaning, duplicate detection
and ordered dictionary totals. The hardest part was validating several date and
amount formats while preserving clear skip reasons. Next, I would add editing and
deleting expenses and support a configurable data directory.
