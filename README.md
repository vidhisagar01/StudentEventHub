# Student Event Hub
**LJ University · L J Institute of Computer Applications**
Integrated MCA (5-Year) · Semester I · AI-Assisted Practical Examination

---

## Project Overview

Student Event Hub is a single-page college event management website paired with a Python data processing tool. It allows students to browse upcoming college events, explore categories, and contact the student council.

The Python tool reads event data from a CSV file, supports filtering by category, seat counting, and chronological sorting — all verified by pre-written automated tests.

---

## Folder Structure

```
StudentEventHub_<RollNo>/
├── index.html              ← Semantic HTML5 page (A1, A2, A3)
├── style.css               ← External CSS — variables, Flexbox, Grid, responsive (A2, A3)
├── events.csv              ← 10 college events data file
├── events_processor.py     ← Python events tool — 4 required functions (A4)
├── test_events.py          ← PRE-WRITTEN pytest tests — DO NOT MODIFY (A5)
├── test_output.txt         ← Output from running pytest (A5)
├── expected_output.txt     ← Reference output format
├── event_circular.docx     ← AI-assisted Word circular (B1)
├── event_budget.xlsx       ← Budget analysis with SUMIF, pivot, chart (B2)
├── event_poster.png        ← AI-generated event poster (B3)
├── workflow.md             ← AI reflection document (B4)
├── README.md               ← This file (B5)
└── prompt_log.md           ← Full AI prompt log, Parts A + B
```

---

## How to Run the Python Events Processor

### Prerequisites
- Python 3.8 or higher
- `events.csv` must be in the same directory as `events_processor.py`

### Run the summary report
```bash
python events_processor.py
```
This prints a full summary report: all events sorted by date, seat totals, and counts per category.

### Run the automated tests
```bash
# Install pytest if not already installed
pip install pytest

# Run all 5 pre-written tests
pytest test_events.py -v

# Save output to file
pytest test_events.py -v > test_output.txt
```

### Expected test result
```
5 passed in X.XXs
```

---

## Function Reference

| Function | Parameters | Returns |
|----------|-----------|---------|
| `load_events(filepath)` | Path to CSV string | `list[dict]` — all events, or `[]` if file missing |
| `filter_by_category(events, category)` | events list, category string | `list[dict]` — matching events (case-insensitive) |
| `count_seats(events)` | events list | `int` — total seats |
| `get_upcoming_events(events)` | events list | `list[dict]` — sorted by Date ascending |

---

## CSV Format

`events.csv` uses this header row:
```
Name,Date,Venue,Category,Seats
```
- **Date** format: `YYYY-MM-DD`
- **Seats** values are integers (converted automatically by `load_events`)

---

## Web Page

Open `index.html` in any modern browser. No server needed.

To test responsive layout: open browser DevTools → toggle device toolbar → set width to ≤ 480 px (mobile) or ≥ 769 px (desktop).

---

## AI Tools Used

See `prompt_log.md` for a full record of every AI prompt, the tool used, the category tag, and the decisions made based on AI output.

---

*Submitted by: ___________________ | Roll No: ___________ | Date: ___________*
