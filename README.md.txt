# logbook

A lightweight, zero-dependency Python CLI tool for logging study sessions, expenses, or quick notes into a local JSON file.

## Features
- Add categorized entries with automatic UTC timestamps
- List all entries with a running total
- Filter entries by category
- Zero external dependencies (Python standard library only)

## How to Run

Add a new entry:
```bash
python logbook.py add --category study --title "Git workflow refresher" --amount 1.5
python logbook.py add --category food --title "Coffee" --amount 4.25
