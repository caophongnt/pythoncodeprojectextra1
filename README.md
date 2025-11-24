# Student Manager

A small interactive Python script to manage student subjects, view grades, and calculate GPA. The script is `student_manager.py` and uses plain JSON or CSV files as its data store.

**Prerequisites**
- Python 3.8 or newer installed.
- No external Python packages required (uses stdlib modules `json`, `csv`, `os`).

**Quick Start (Windows PowerShell)**
1. Open PowerShell and change to the directory containing `student_manager.py` (if needed):

```powershell
cd "c:\Users\ADMIN\EXTRA A"
```

2. Run the script:

```powershell
python student_manager.py
```

3. When prompted, enter a data filename to load or create (example: `data.json` or `data.csv`). If the file does not exist, the program will start with an empty dataset and you can add subjects and save later.

**Supported Data Formats**
- JSON: file must contain an object with a `subjects` array. Example:

```json
{
  "subjects": [
    {"name": "Mathematics", "semester": "2025-1", "credit": 3, "score": 8.5},
    {"name": "Physics", "semester": "2025-1", "credit": 4, "score": 7.0}
  ]
}
```

- CSV: first row is header with columns `name,semester,credit,score`. Example:

```csv
name,semester,credit,score
Mathematics,2025-1,3,8.5
Physics,2025-1,4,7.0
```

Make sure files are encoded in UTF-8 to preserve non-ASCII characters.

**Interactive Menu (what each option does)**
- 1. Add Subject: enter subject name, semester, credit (integer), and score (float).
- 2. Edit Subject: select subject by its number, press Enter to keep existing values.
- 3. Delete Subject: remove a subject by number.
- 4. View Subjects: prints the current subject list (index, name, semester, credit, score).
- 5. Calculate GPA by Semester: input a semester string (exact match) to compute that semester's GPA.
- 6. Calculate Overall GPA: computes GPA across all subjects.
- 7. Save Data: writes current data back to the same filename you provided when starting the script.
- 8. Exit: quit the program.

Notes on input types:
- `credit` must be an integer (e.g., `3`).
- `score` must be a number (float allowed, e.g., `8.5`).
- If you enter invalid numeric values the program may raise an exception; enter valid numbers when prompted.

**Example workflow**
- Start program: `python student_manager.py`
- Enter filename: `data.json` (or `data.csv`)
- Add subjects (menu option 1)
- View subjects (option 4)
- Save data (option 7)
- Exit (option 8)

**Troubleshooting**
- If the program does not find the file you entered, it will start with an empty dataset — just add subjects and save.
- If you get encoding issues when opening files, ensure the file is saved as UTF-8.
- If you accidentally enter non-numeric text for credit/score, restart the script and re-enter valid numeric values.

**Extending / Contributing**
- You can add validation and error handling to make user input more robust.
- Add command-line arguments if you want non-interactive usage (for example, pass the filename as a CLI argument).

**Author & License**
- Author: (you)
- License: (add a license if you want)

---

If you want, I can:
- Add a sample `data.json` and `data.csv` file in the same folder.
- Add command-line argument support so you can run `python student_manager.py data.json` directly.
- Improve input validation to avoid crashes on invalid numeric input.

Tell me which of the above you'd like next.
