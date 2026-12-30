 # Unit Converter

A command-line program that converts length, weight and temperature from a menu, shows every result to two decimal places, and handles wrong input without crashing.

**Built for:** Workora Python Development, Task 1 (Command-Line Unit Converter)

## What it does

- 14 conversions in three groups: length, weight and temperature
- One function for each conversion, using exact factors
- Refuses temperatures below absolute zero
- Reads amounts with spaces, minus signs and commas (1,500 and 1,00,000 both work)
- Shows each result to two decimal places
- Wrong menu choices, empty answers and words never crash it; 0 or q quits

## Run it

1. Install Python 3.10 or newer.
2. Start the menu: `python converter.py`.
3. Make the sample run below: `python converter.py --replay data/sample-session.txt`.
4. Run the checks: `python check.py`.

## How I checked it

- `python check.py` runs the checks that came with the task.
- I also ran the replay file to test the full menu, including valid conversions and wrong input.
- I retested repeated selections, comma-separated amounts, and temperatures below absolute zero.

## Sample run

```text
Unit converter: choose a number, then type the amount.
  Length                       Weight                       Temperature
  1  km to miles               7  kg to pounds             11  Celsius to Fahrenheit
  2  miles to km               8  pounds to kg             12  Fahrenheit to Celsius
  3  m to feet                 9  g to ounces              13  Celsius to Kelvin
  4  feet to m                10  ounces to g              14  Kelvin to Celsius
  5  cm to inches
  6  inches to cm
  0  quit
Choose a conversion (0 to quit): 1
Enter amount in km: 21.1
  21.10 km = 13.11 miles
Choose a conversion (0 to quit): 11
Enter amount in Celsius: 37
  37.00 Celsius = 98.60 Fahrenheit
Choose a conversion (0 to quit): 7
Enter amount in kg: 65
  65.00 kg = 143.30 pounds
Choose a conversion (0 to quit): seven
  Invalid choice 'seven'. Enter a whole number from 0 to 14.
Choose a conversion (0 to quit): 15
  Choice must be between 0 and 14.
Choose a conversion (0 to quit): 3
Enter amount in m: 1,500
  1500.00 m = 4921.26 feet
Choose a conversion (0 to quit): 5
Enter amount in cm: 12cm
  Could not read '12cm' as a number.
Choose a conversion (0 to quit): 14
Enter amount in Kelvin: -5
  Temperature cannot be below absolute zero (0 K).
Choose a conversion (0 to quit): 0
Done: 4 conversions. Goodbye.
```

## What this project taught me

This project introduced me to organizing a Python program into focused functions and a menu loop. Handling invalid menu choices and amounts was challenging because the program needed to show an error and continue instead of crashing. Next, I would add more conversion units and improve the menu layout.
