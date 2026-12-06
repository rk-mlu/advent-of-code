"""Shared Advent of Code helpers."""

import argparse
import logging
import os.path
from pathlib import Path
import re


def read_input(script_path, *, description=None):
    """Read the input selected on the command line for a day script."""
    parser = argparse.ArgumentParser(description=description)
    inputs = parser.add_mutually_exclusive_group()
    inputs.add_argument(
        "--input",
        type=Path,
        help="Read a local file instead of input1.txt. Relative paths start in the day directory.",
    )
    inputs.add_argument(
        "--example",
        dest="input",
        action="store_const",
        const=Path("example.txt"),
        help="Read example.txt from the day directory.",
    )
    args = parser.parse_args()

    day_dir = Path(script_path).resolve().parent
    year, day_name = day_dir.parent.name, day_dir.name
    if not re.fullmatch(r"[0-9]{4}/day(?:0[1-9]|1[0-9]|2[0-5])", f"{year}/{day_name}"):
        parser.error("Copy the template into a YYYY/dayDD/ directory first.")

    if args.input is None:
        return dl_data(int(day_name[3:]), int(year), day_dir / "input1.txt")

    input_path = day_dir / args.input
    if not input_path.is_file():
        parser.error(f"Input file not found: {input_path}")
    return get_input(input_path)


def dl_data(day, year, fname="input1.txt"):

    if not os.path.isfile(fname):
        try :
            from aocd import get_data
        except ImportError:
            logging.error("Import of get_data from _aocd_ failed.")
            logging.error("Run 'uv sync --locked' and start the solution with 'uv run'.")
            raise 

        print(f"Downloading input for day {day} of year {year}...")
        data = get_data(day=day, year=year)
        
        with open(fname, "w") as file:
            file.write(data)
    else :
        data = get_input(fname)

    return data
    
def get_input(fname='input1.txt'):
    """ read input file and return it as string """

    with open(fname, 'r') as file:
        data = file.read()

    return data
