"""conversions.py: one function for each conversion, and the table the menu is built from.

Done for you: the factors, km_to_miles() (the pattern for every other function) and the CONVERSIONS table.
Yours: TODO 1 and TODO 2. Run "python check.py" after each one.
"""
from __future__ import annotations

# These factors are exact by definition, not rounded measurements: since 1959 an inch has been exactly 2.54 cm,
# and a pound is defined as exactly 0.45359237 kg. Every other length and weight factor here follows from those.
METRES_PER_MILE = 1609.344
METRES_PER_FOOT = 0.3048
CM_PER_INCH = 2.54
KG_PER_POUND = 0.45359237
GRAMS_PER_OUNCE = 28.349523125          # an ounce is 1/16 of a pound

ABSOLUTE_ZERO_C = -273.15               # the coldest possible temperature, in degrees Celsius


# ------------------------------------------------------------------------------ TODO 1: length and weight
# --- Length ---
def km_to_miles(km: float) -> float:
    """Convert kilometers to miles."""
    return km * 0.621371192237334

def miles_to_km(miles: float) -> float:
    """Convert miles to kilometers."""
    return miles * 1.609344

def meters_to_feet(meters: float) -> float:
    """Convert meters to feet."""
    return meters / 0.3048

def metres_to_feet(metres: float) -> float:
    """Convert metres to feet."""
    return meters_to_feet(metres)

def feet_to_meters(feet: float) -> float:
    """Convert feet to meters."""
    return feet * 0.3048

def feet_to_metres(feet: float) -> float:
    """Convert feet to metres."""
    return feet_to_meters(feet)

def cm_to_inches(cm: float) -> float:
    """Convert centimeters to inches."""
    return cm / 2.54

def inches_to_cm(inches: float) -> float:
    """Convert inches to centimeters."""
    return inches * 2.54

# --- Weight ---
def kg_to_pounds(kg: float) -> float:
    """Convert kilograms to pounds."""
    return kg / 0.45359237

def pounds_to_kg(pounds: float) -> float:
    """Convert pounds to kilograms."""
    return pounds * 0.45359237

def grams_to_ounces(grams: float) -> float:
    """Convert grams to ounces."""
    return grams / 28.349523125

def ounces_to_grams(ounces: float) -> float:
    """Convert ounces to grams."""
    return ounces * 28.349523125

# ------------------------------------------------------------------------------ TODO 2: temperature
def celsius_to_fahrenheit(c: float) -> float:
    """Convert Celsius to Fahrenheit."""
    if c < -273.15:
        raise ValueError("Temperature cannot be below absolute zero (-273.15 °C).")
    return (c * 9 / 5) + 32

def fahrenheit_to_celsius(f: float) -> float:
    """Convert Fahrenheit to Celsius."""
    if f < -459.67:
        raise ValueError("Temperature cannot be below absolute zero (-459.67 °F).")
    return (f - 32) * 5 / 9

def celsius_to_kelvin(c: float) -> float:
    """Convert Celsius to Kelvin."""
    if c < -273.15:
        raise ValueError("Temperature cannot be below absolute zero (-273.15 °C).")
    return c + 273.15

def kelvin_to_celsius(k: float) -> float:
    """Convert Kelvin to Celsius."""
    if k < 0:
        raise ValueError("Temperature cannot be below absolute zero (0 K).")
    return k - 273.15


# ------------------------------------------------------------------------------ the menu's table (done)
# (group, from unit, to unit, function). The menu numbers them 1, 2, 3 and so on in this order. To add a
# conversion, write its function above and add one line here: the menu and the checks pick it up.
CONVERSIONS = [
    ('Length', 'km', 'miles', km_to_miles),
    ('Length', 'miles', 'km', miles_to_km),
    ('Length', 'm', 'feet', metres_to_feet),
    ('Length', 'feet', 'm', feet_to_metres),
    ('Length', 'cm', 'inches', cm_to_inches),
    ('Length', 'inches', 'cm', inches_to_cm),
    ('Weight', 'kg', 'pounds', kg_to_pounds),
    ('Weight', 'pounds', 'kg', pounds_to_kg),
    ('Weight', 'g', 'ounces', grams_to_ounces),
    ('Weight', 'ounces', 'g', ounces_to_grams),
    ('Temperature', 'Celsius', 'Fahrenheit', celsius_to_fahrenheit),
    ('Temperature', 'Fahrenheit', 'Celsius', fahrenheit_to_celsius),
    ('Temperature', 'Celsius', 'Kelvin', celsius_to_kelvin),
    ('Temperature', 'Kelvin', 'Celsius', kelvin_to_celsius),
]
