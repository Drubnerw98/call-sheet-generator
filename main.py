import argparse
import csv
from pathlib import Path


def parse_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        return list(reader)


def format_call_sheet(rows: list[dict[str, str]]) -> str:
    lines: list[str] = []

    lines.append("# Call Sheet\n")
    lines.append("## Crew & Talent\n")

    lines.append("| Name | Role | Call Time | Notes |")
    lines.append("| --- | --- | --- | --- |")

    for row in rows:
        name = row.get("name", "").strip()
        role = row.get("role", "").strip()
        call_time = row.get("call_time", "").strip()
        notes = row.get("notes", "").strip()
        lines.append(f"| {name} | {role} | {call_time} | {notes} |")

    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate a simple call sheet from a CSV file.")
    parser.add_argument("input", help="Path to CSV file with columns: name, role, call_time, notes")
    args = parser.parse_args()

    input_path = Path(args.input)
    if not input_path.exists():
        raise SystemExit(f"Input file not found: {input_path}")

    rows = parse_csv(input_path)
    output = format_call_sheet(rows)
    print(output)


if __name__ == "__main__":
    main()
