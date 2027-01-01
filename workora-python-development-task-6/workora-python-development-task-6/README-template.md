# Spending Analysis with pandas

Made-up student expenses from August to November 2026, cleaned with pandas, then added up by month and by
category.

**Built for:** Workora Python Development, Task 6 (Spending Analysis with pandas)

## Files

- `2-spending-analysis.ipynb`: the notebook, with every step and its output
- `python_expenses_messy_v1.csv`: the messy file I started from
- `python_expenses_clean.csv`: the clean data
- `fix-log.csv`: every fix I made, and how many rows it changed
- `chart-monthly-total.png` and `chart-category-share.png`: the two charts

## Charts

![Total spending by month](chart-monthly-total.png)

![Share of spending by category](chart-category-share.png)

## Five findings

1. November had the highest monthly spending at Rs 61,700, which was Rs 7,065 more than September, the lowest month at Rs 54,635.
2. Shopping was the largest category at Rs 54,560, or 23.0% of total spending.
3. Shopping and Groceries together made up Rs 99,540, or 42.1% of all spending.
4. Rent accounted for Rs 36,000, or 15.2% of total spending.
5. Health was the smallest category at Rs 6,105, or 2.6% of total spending.

## What I fixed

The analysis trimmed extra spaces from 2 rows, read all 237 dates using the ISO, day-first slash, and written-month formats, cleaned 19 amount values containing `Rs` or commas, corrected category spellings in 41 rows, mapped Utilities to Bills, Transport to Travel, and Medical to Health, dropped 16 rows with missing amounts, and removed 4 exact duplicate rows.

## What this project taught me

Using pandas to standardize mixed text formats made it possible to calculate reliable totals from messy source data. The hardest part was deciding how to handle ambiguous categories and unusable rows without inventing or retaining incorrect spending. I would add validation rules and a small automated test next so future expense files can be cleaned consistently.
