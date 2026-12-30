"""expenses.py: reading, checking, saving and adding up expenses.

An expense is a dictionary with four keys, the same as the four columns of the CSV file:
    {'date': '2026-08-01', 'category': 'Bills', 'amount': 1580.0, 'note': 'Gas cylinder'}
Dates are kept as text in the form YYYY-MM-DD: it sorts in date order, and date[:7] is the month.

Done for you: the categories, the fixes for misspelt categories, check_row() and copy_key().
Yours: TODO 1 to TODO 6. Run "python check.py" after each one.
"""
from __future__ import annotations

import csv
import math
from datetime import datetime
from pathlib import Path

FIELDS = ['date', 'category', 'amount', 'note']        # the columns of every expenses file, in this order

CATEGORIES = ['Bills', 'Entertainment', 'Food', 'Groceries', 'Health', 'Rent', 'Shopping', 'Travel']

# Spellings found in the messy practice file, and the category each one means. Keys are lowercase.
CATEGORY_FIXES = {
    'bill': 'Bills', 'utilities': 'Bills',
    'entertainmnt': 'Entertainment',
    'fod': 'Food',
    'grocery': 'Groceries', 'grocries': 'Groceries',
    'medical': 'Health',
    'shoping': 'Shopping',
    'transport': 'Travel', 'travl': 'Travel',
}

DATE_FORMATS = ['%Y-%m-%d', '%d/%m/%Y', '%d %b %Y']      # 2026-08-05, 05/08/2026 (day first), 5 Aug 2026


# ------------------------------------------------------------------------------ TODO 1: amounts
def parse_amount(text: str | None) -> float:
    """'1580', 'Rs 1580', 'Rs 1,580' or '1,580.50' -> 1580.0 (or 1580.5).
    Raises ValueError with one of these messages, which the import report groups by:
        'amount is blank'                       nothing there, or only spaces
        "amount 'N/A' is not a number"          anything else that is not a number (with what was there)
        'amount must be more than 0'            zero, negative, nan or infinity"""
    if text is None or not str(text).strip():
        raise ValueError('amount is blank')

    original = str(text).strip()
    cleaned = original
    if cleaned.upper().startswith('RS'):
        cleaned = cleaned[2:].strip()
    elif cleaned.upper().startswith('INR'):
        cleaned = cleaned[3:].strip()
    cleaned = cleaned.replace(',', '').strip()

    try:
        amount = float(cleaned)
    except (TypeError, ValueError):
        raise ValueError(f"amount '{original}' is not a number")

    if not math.isfinite(amount) or amount <= 0:
        raise ValueError('amount must be more than 0')
    return amount


# ------------------------------------------------------------------------------ TODO 2: dates
def parse_date(text: str | None) -> str:
    """'2026-08-05', '05/08/2026' or '5 Aug 2026' -> '2026-08-05'. Try each of DATE_FORMATS in turn.
    Anything else, or a date that does not exist (such as 31/02/2026), raises ValueError:
        "date '2026/08/05' is not a date in a known format" """
    if text is None:
        raise ValueError("date 'None' is not a date in a known format")
    original = str(text).strip()
    for date_format in DATE_FORMATS:
        try:
            parsed = datetime.strptime(original, date_format)
            return parsed.strftime('%Y-%m-%d')
        except ValueError:
            continue
    raise ValueError(f"date '{original}' is not a date in a known format")


# ------------------------------------------------------------------------------ TODO 3: categories
def clean_category(text: str | None) -> str:
    """' food ', 'FOOD' or 'Fod' -> 'Food': ignore case and spaces around, then use CATEGORY_FIXES for
    spellings that are not a category's own name. Anything else raises ValueError:
        "category 'Pets' is not one of the categories" """
    if text is None:
        raise ValueError("category 'None' is not one of the categories")
    original = str(text).strip()
    key = original.lower()
    if key in CATEGORIES:
        return key
    for category in CATEGORIES:
        if category.lower() == key:
            return category
    if key in CATEGORY_FIXES:
        return CATEGORY_FIXES[key]
    raise ValueError(f"category '{original}' is not one of the categories")


def check_row(row: dict) -> dict:
    """One row as csv.DictReader gives it (every value is text) -> a clean expense. Done for you.
    The first problem found raises ValueError, so a row is either fully clean or not used at all."""
    return {'date': parse_date(row.get('date')),
            'category': clean_category(row.get('category')),
            'amount': parse_amount(row.get('amount')),
            'note': (row.get('note') or '').strip()}


def copy_key(expense: dict) -> tuple:
    """What makes two expenses the same: date, category, amount and note. Done for you."""
    return expense['date'], expense['category'], round(expense['amount'], 2), expense['note'].lower()


# ------------------------------------------------------------------------------ TODO 4: the expenses file
def save_expense(path: Path, expense: dict):
    """Add one expense to the end of the CSV file at path, with the csv module.
    A new (or empty) file gets the header line first. Write the amount with two decimal places."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    needs_header = not path.exists() or path.stat().st_size == 0
    with path.open('a', newline='', encoding='utf-8') as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        if needs_header:
            writer.writeheader()
        writer.writerow({
            'date': expense['date'],
            'category': expense['category'],
            'amount': f"{float(expense['amount']):.2f}",
            'note': expense['note'],
        })


def load_expenses(path: Path) -> list[dict]:
    """Every expense saved in the CSV file at path, in file order, with each amount as a float.
    A file that does not exist yet means no expenses: return an empty list."""
    path = Path(path)
    if not path.exists():
        return []
    expenses = []
    with path.open('r', newline='', encoding='utf-8') as file:
        for row in csv.DictReader(file):
            if not row or not row.get('date'):
                continue
            expenses.append({
                'date': row['date'],
                'category': row['category'],
                'amount': float(row['amount']),
                'note': row.get('note') or '',
            })
    return expenses


# ------------------------------------------------------------------------------ TODO 5: totals
def totals_by_category(expenses: list[dict]) -> dict[str, float]:
    """{'Bills': 1580.0, 'Food': 935.0, ...}: the total for each category that has expenses,
    biggest total first, each rounded to two decimal places."""
    totals = {}
    for expense in expenses:
        category = expense['category']
        totals[category] = totals.get(category, 0.0) + float(expense['amount'])
    totals = {key: round(value, 2) for key, value in totals.items()}
    return dict(sorted(totals.items(), key=lambda item: (-item[1], item[0])))


def totals_by_month(expenses: list[dict]) -> dict[str, float]:
    """{'2026-08': 41210.0, '2026-09': ...}: the total for each month that has expenses, oldest month
    first, each rounded to two decimal places. The month is the first 7 characters of the date."""
    totals = {}
    for expense in expenses:
        month = expense['date'][:7]
        totals[month] = totals.get(month, 0.0) + float(expense['amount'])
    totals = {key: round(value, 2) for key, value in totals.items()}
    return dict(sorted(totals.items()))


# ------------------------------------------------------------------------------ TODO 6: importing a messy file
def import_rows(path: Path, existing: list[dict]) -> tuple[list[dict], list[tuple[int, str]]]:
    """Read a messy CSV file and return (new, skipped).
    new:     the clean expenses to add, in file order
    skipped: (line number, reason) for every row left out. The header is line 1, so the first row
             is line 2: the same number a spreadsheet or VS Code shows.
    A row is left out when check_row() raises ValueError (the reason is its message), when it is the
    same as an earlier row of this file ('copy of an earlier row'), or when it is the same as an
    expense in existing ('already in the expenses file'). copy_key() says when two are the same."""
    new = []
    skipped = []
    seen = set()
    existing_keys = {copy_key(expense) for expense in existing}

    with Path(path).open('r', newline='', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        for row in reader:
            line_number = reader.line_num
            try:
                expense = check_row(row)
            except ValueError as error:
                skipped.append((line_number, str(error)))
                continue

            key = copy_key(expense)
            if key in existing_keys:
                skipped.append((line_number, 'already in the expenses file'))
            elif key in seen:
                skipped.append((line_number, 'copy of an earlier row'))
            else:
                seen.add(key)
                new.append(expense)
    return new, skipped
