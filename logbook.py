import argparse
import json
from datetime import datetime, timezone
from pathlib import Path

DATA_FILE = Path("entries.json")


def load_entries() -> list[dict]:
    if not DATA_FILE.exists():
        return []
    with DATA_FILE.open("r", encoding="utf-8") as f:
        return json.load(f)


def save_entries(entries: list[dict]) -> None:
    with DATA_FILE.open("w", encoding="utf-8") as f:
        json.dump(entries, f, indent=2)


def add_entry(category: str, title: str, amount: float) -> None:
    entries = load_entries()
    entry = {
        "id": len(entries) + 1,
        "timestamp": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "category": category.strip().lower(),
        "title": title.strip(),
        "amount": round(float(amount), 2),
    }
    entries.append(entry)
    save_entries(entries)
    print(f"Added #{entry['id']}: [{entry['category']}] {entry['title']} (${entry['amount']:.2f})")


def list_entries(category: str | None = None) -> None:
    entries = load_entries()
    if category:
        target = category.strip().lower()
        entries = [e for e in entries if e["category"] == target]

    if not entries:
        print("No entries found.")
        return

    total = 0.0
    for e in entries:
        total += e["amount"]
        print(f"#{e['id']:02d} | {e['timestamp'][:10]} | {e['category']:<10} | {e['title']} | ${e['amount']:.2f}")
    print(f"Total: ${total:.2f}")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Simple JSON-backed CLI logbook.")
    subparsers = parser.add_subparsers(dest="command", required=True)

    add_p = subparsers.add_parser("add", help="Add a new log entry")
    add_p.add_argument("--category", required=True, help="e.g., study, food, tools")
    add_p.add_argument("--title", required=True, help="Short description")
    add_p.add_argument("--amount", type=float, required=True, help="Numeric value or cost")

    list_p = subparsers.add_parser("list", help="List entries and total")
    list_p.add_argument("--category", help="Optional category filter")

    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    if args.command == "add":
        add_entry(args.category, args.title, args.amount)
    elif args.command == "list":
        list_entries(args.category)


if __name__ == "__main__":
    main()