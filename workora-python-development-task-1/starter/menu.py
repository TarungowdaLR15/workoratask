"""menu.py: the menu, reading what the user types, and showing the results.

Done for you: show_menu() prints the menu from the CONVERSIONS table.
Yours: TODO 3 to TODO 6. Run "python check.py" after each one.

run() does not call input() and print() by name: it gets them as ask and say. The real program passes
input and print; check.py passes stand-ins that type answers and collect the lines, which is how a program
that talks to a person can still be tested automatically.
"""
from __future__ import annotations

import math
from traceback import print_exc

from conversions import CONVERSIONS

QUIT_WORDS = {'0', 'q', 'quit', 'exit'}
PROMPT = 'Choose a conversion (0 to quit): '


def show_menu(say=print):
    """Print the menu: one column for each group (Length, Weight, Temperature). Done for you."""
    groups: dict[str, list[str]] = {}
    for number, (group, unit_from, unit_to, _) in enumerate(CONVERSIONS, 1):
        groups.setdefault(group, []).append(f'{number:>3}  {unit_from} to {unit_to}')
    width = max(len(line) for lines in groups.values() for line in lines) + 3
    columns = list(groups.items())
    say('Unit converter: choose a number, then type the amount.')
    say(''.join(f'  {group:<{width - 2}}' for group, _ in columns).rstrip())
    for row in range(max(len(lines) for _, lines in columns)):
        cells = [lines[row] if row < len(lines) else '' for _, lines in columns]
        say(''.join(f'{cell:<{width}}' for cell in cells).rstrip())
    say('  0  quit')


# ------------------------------------------------------------------------------ TODO 3: the menu choice
def read_choice(text: str, max_choice: int = 14) -> int | None:
    """Turn a menu answer into a number, or None to quit."""
    raw = text.strip()
    if raw.lower() in QUIT_WORDS:
        return None
    try:
        choice = int(raw)
    except (ValueError, AttributeError):
        raise ValueError(
            f"Invalid choice '{raw}'. Enter a whole number from 0 to {max_choice}."
        )
    if choice < 0 or choice > max_choice:
        raise ValueError(f"Choice must be between 0 and {max_choice}.")
    return choice


# ------------------------------------------------------------------------------ TODO 4: the amount
def read_number(text: str) -> float:
    """Read an amount containing spaces, minus signs, and digit separators."""
    raw = text.strip()
    if not raw:
        raise ValueError("Enter an amount; the value cannot be empty.")
    normalized = raw.replace(',', '').replace(' ', '')
    try:
        amount = float(normalized)
    except (ValueError, AttributeError):
        raise ValueError(f"Could not read '{raw}' as a number.")
    if not math.isfinite(amount):
        raise ValueError(f"'{raw}' is not a finite number.")
    return amount


# ------------------------------------------------------------------------------ TODO 5: the result line
def format_result(amount: float, unit_from: str, result: float, unit_to: str) -> str:
    """Format a conversion result to two decimal places."""
    amount_display = 0.0 if abs(amount) < 0.005 else amount
    result_display = 0.0 if abs(result) < 0.005 else result
    return f"{amount_display:.2f} {unit_from} = {result_display:.2f} {unit_to}"


# ------------------------------------------------------------------------------ TODO 6: the menu loop
def run(ask=input, say=print) -> int:
    """Run the menu until the user quits or input ends."""
    done = 0
    show_menu(say)
    while True:
        try:
            choice = read_choice(ask(PROMPT), len(CONVERSIONS))
            if choice is None:
                break
            label, unit_from, unit_to, func = CONVERSIONS[choice - 1]
            amount = read_number(ask(f"Enter amount in {unit_from}: "))
            result = func(amount)
        except ValueError as err:
            say(f"  {err}")
            continue
        except (EOFError, KeyboardInterrupt):
            break
        say(f"  {format_result(amount, unit_from, result, unit_to)}")
        done += 1
    return done
