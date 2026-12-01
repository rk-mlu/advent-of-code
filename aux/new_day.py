"""Prepare a new Advent of Code day from the local template."""

import argparse
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("year", type=int, help="Event year, e.g. 2026")
    parser.add_argument("day", type=int, choices=range(1, 26), metavar="DAY", help="Day number (1–25)")
    args = parser.parse_args()
    if not 2015 <= args.year <= 9999:
        parser.error("year must be between 2015 and 9999")

    aux_dir = Path(__file__).resolve().parent
    repo_dir = aux_dir.parent
    day_dir = Path(str(args.year)) / f"day{args.day:02d}"

    try:
        template = (aux_dir / "template.py").read_bytes()
        _, newline, body = template.partition(b"\n")
        header = f'"""Advent of Code {args.year} -- Day {args.day:02d}."""'.encode("ascii")
        solution = header + newline + body
        (repo_dir / day_dir).mkdir(parents=True, exist_ok=True)
        for filename, contents in (("main.py", solution), ("example.txt", b"")):
            path = day_dir / filename
            try:
                with (repo_dir / path).open("xb") as file:
                    file.write(contents)
            except FileExistsError:
                print(f"Already exists: {path}")
            else:
                print(f"Created: {path}")
    except OSError as error:
        parser.exit(1, f"Could not prepare puzzle: {error}\n")

    print("\nFrom the repository root, after filling in example.txt:")
    print(f"uv run --locked python {(day_dir / 'main.py').as_posix()} --input example.txt")


if __name__ == "__main__":
    main()
