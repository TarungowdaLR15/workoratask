# File Organiser

A Python script that sorts the loose files in a folder into Images, Documents, Videos and other sub-folders by type, with a dry run first and a log of every move.

**Built for:** Workora Python Development, Task 5 (File Organiser Automation Script)

## What it does

- Sorts files by extension, capitals ignored, into Images, Documents, Audio, Videos, Code, Archives and Other
- A dry run (--dry-run) that shows every planned move and changes nothing
- Never overwrites: a name that is taken gets a number, such as logo (2).png
- Writes every move and every error to organiser-log.txt, with the time
- Leaves sub-folders and hidden files alone, and refuses to run on your home folder
- Keeps going when one file cannot be moved, and reports it

## Run it

1. Install Python 3.10 or newer.
2. Make a copy of the practice folder to work on: `python make_practice_copy.py`.
3. See the plan first: `python organise.py practice/messy_folder --dry-run`.
4. Sort the files: `python organise.py practice/messy_folder`, then read organiser-log.txt.
5. Run the checks: `python check.py`.

## How I checked it

- `python check.py` passes all 14 provided checks.
- I ran `make_practice_copy.py`, followed by a dry run and a real run on `practice/messy_folder`.
- The real run moved 26 files with 0 errors and left the hidden `.settings` file alone.

## Run it safely

**Only practise on a copy.** Never point this script at an important or irreplaceable folder.

1. From this `starter` folder, create a fresh practice copy:
   ```powershell
   python make_practice_copy.py
   ```
2. Preview the changes without modifying or logging them:
   ```powershell
   python organise.py practice/messy_folder --dry-run
   ```
3. Read the complete preview. If it looks correct, perform the real run:
   ```powershell
   python organise.py practice/messy_folder
   ```
4. Review `organiser-log.txt` (or use `--log sample-organiser-log.txt`) and verify the moved files.

The script refuses missing folders, the home folder and common personal folders, the project folder itself, and the folder's parent when it is the filesystem root. It also does not sort sub-folders or hidden files.

## Special cases

- Extension matching is case-insensitive, so `LOGO.PNG` and `logo.png` go to Images.
- Files with no extension or an unknown extension go to `Other`.
- Hidden files whose names start with `.` are left alone.
- Sub-folders and everything inside them are left alone.
- Existing or duplicate names are numbered, such as `logo (2).png`.
- A file that cannot be moved, for example if it disappears or is open, is logged as `ERROR` and the remaining files are still processed.

## Sample log

The complete sample is in [sample-organiser-log.txt](sample-organiser-log.txt).

```text
2026-12-31 14:20:36  START  organising practice/messy_folder
2026-12-31 14:20:36  MOVED  app.js -> Code
2026-12-31 14:20:36  MOVED  LOGO.PNG -> Images/LOGO (2).PNG
2026-12-31 14:20:36  MOVED  meeting.notes.2026.txt -> Documents
2026-12-31 14:20:36  MOVED  VID_20261102_183001.mp4 -> Videos
2026-12-31 14:20:36  END    26 moved, 0 errors
```

## What this project taught me

This project introduced me to `pathlib`, command-line options, collision-safe file names and time-stamped logging. The hardest part was handling duplicate names consistently without changing or losing files. Next, I would add an optional category configuration file and a summary of moves grouped by category.
