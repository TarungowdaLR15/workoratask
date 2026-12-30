# Grade Book

A grade book built with Python classes: students and courses with methods to add marks, averages turned into grades with a clear table, everything saved as JSON, and unit tests.

**Built for:** Workora Python Development, Task 3 (Student Grade Book with Classes)

![The tool running in a terminal](screenshot.png)

## What it does

- Student and Course classes with methods to add marks and work out averages
- A grading table that turns an average into a grade, A+ to F
- Marks outside 0 to 100, text and duplicates are refused with a clear message
- Saves and loads the whole grade book as readable JSON
- A class report with course averages and the top student in each course
- Unit tests with unittest, including the edge cases and the errors

## Run it

1. Install Python 3.10 or newer.
2. Show the practice class: `python report.py data/class-bsc-cs-sem3.json`.
3. One report card: `python report.py data/class-bsc-cs-sem3.json --student R07`.
4. Record a mark: `python report.py data/class-bsc-cs-sem3.json --add R07 DB 64`.
5. Run the unit tests: `python -m unittest -v`.
6. Run the checks: `python check.py`.

## How I checked it

- `python check.py` runs the checks that came with the task.
- I also ran the unit test suite and tested loading, saving, and report commands with the practice JSON data.

## The classes

- `Student` holds a roll number, name, and course-to-mark dictionary. `add_mark()` validates and records marks; `average()` and `grade()` calculate its results; `to_dict()` and `from_dict()` handle JSON conversion.
- `Course` holds a course code, title, and ordered list of enrolled students. `enrol()` adds students once, `add_mark()` records a student's mark, `average()` averages enrolled students with marks, and `to_dict()` saves roll numbers.
- `GradeBook` holds the student and course dictionaries. It can add records, convert the whole grade book to JSON-compatible data, and save or load a file with `save()` and `load()`.

## Grading table

| Lowest average | Grade | Meaning |
|---:|:---:|---|
| 90 | A+ | Outstanding |
| 80 | A | Excellent |
| 70 | B | Very good |
| 60 | C | Good |
| 50 | D | Fair |
| 40 | E | Pass |
| 0 | F | Not yet passed |

## Tests

- Run all tests from the `starter` folder with `python -m unittest -v`.
- The tests cover grading boundaries, invalid marks, replacement marks, course averages, duplicate enrolment, and saving/loading JSON.
- They use `unittest` assertions such as `assertRaises` to verify that invalid operations fail clearly.

## What this project taught me

I learned how classes can share data and how validation keeps object state consistent. JSON conversion was useful for separating in-memory objects from file storage. The main difficulty was handling every edge case, and the next improvement would be a command for creating and editing students and courses interactively.
