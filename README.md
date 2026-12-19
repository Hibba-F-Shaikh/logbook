# py-logbook

A lightweight, zero-dependency Python CLI tool to track study sessions, expenses, or quick notes in a local `entries.json` file.

## Usage

```bash
python logbook.py add --category study --title "Git workflow refresher" --amount 1.5
python logbook.py add --category food --title "Coffee" --amount 4.25
python logbook.py list
python logbook.py list --category study