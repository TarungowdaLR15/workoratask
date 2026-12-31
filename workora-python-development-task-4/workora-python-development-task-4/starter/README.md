# Weather Report

A command-line program that looks up any city with the free Open-Meteo API and prints the temperature, the chance of rain and the wind, with a plain message for every error.

**Built for:** Workora Python Development, Task 4 (Weather Report from a Public API)

![The tool running in a terminal](screenshot.png)

## What it does

- Finds the city with the geocoding API, and narrows it with a country: "Leh, India"
- Fetches the weather now and today's forecast for that place, in its own time zone
- Prints temperature, chance of rain and wind speed in a readable report
- A plain message for an unknown city, no internet, a slow answer or a refused request
- Works offline with saved answers (--saved data/saved), which is also how it is tested
- Needs no API key, so there is no secret to leak

## Run it

1. Install Python 3.10 or newer.
2. Make a virtual environment and install requests: `pip install -r requirements.txt`.
3. Get the weather: `python weather.py Pune` (or `python weather.py "Leh, India"`).
4. Without the internet: `python weather.py Pune --saved data/saved`.
5. Run the checks: `python check.py`.

## How I checked it

- `python check.py` runs the checks that came with the task.
- I also ran the offline Pune and Leh examples and tested unknown-city handling.
- I verified that all API requests use a 10-second timeout.

## Sample output

```text
Pune, Maharashtra, India
Weather now: 23.7 °C, clear sky
Today: low 19.8 °C, high 32.2 °C
Chance of rain: 0%
Wind: 6.8 km/h
```

The sample above was produced by a live call to Open-Meteo.

## Errors it handles

- Unknown city: `Sorry: No place called 'Pnue' was found. Check the spelling, or add the country: Pune, India.`
- No internet: `Sorry: Could not reach the weather service. Check your internet connection.`
- Slow response: `Sorry: The weather service did not answer within 10 seconds. Try again later.`

## Data

Weather data by [Open-Meteo.com](https://open-meteo.com/), under the [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) licence. The API is free for non-commercial use and needs no key.

## What this project taught me

This project showed me how to turn public API JSON responses into a simple command-line report. Handling status codes, timeouts, missing values and network errors separately made the program more reliable. Next, I would add unit tests for more weather codes and request-failure cases.
