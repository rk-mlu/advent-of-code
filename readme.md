# Advent of Code

This repository contains a few of my solutions to some of the puzzles from the
[Advent of Code][aoc].

Advent of Code is created by [Eric Wastl](https://github.com/topaz) and is
an Advent calendar consisting of programming puzzles released daily in December.
The design of the puzzle and the puzzle inputs are the work of Eric Wastl.

The solution (attempts) found in this repository are all written in Python.

## Setup

Install [uv][uv], then clone the repository and sync the locked dependencies:

```sh
git clone https://github.com/rk-mlu/advent-of-code.git
cd advent-of-code
uv sync --locked
```

The project requires Python 3.11.5 or newer. uv uses Python 3.14 by default and
installs it if needed. There is no need to activate the virtual environment.
Run scripts with `uv run --locked python`.
Older solutions often expect to be run from their own day directory, for example:

```sh
cd 2025/day01
uv run --locked python day01.py
```

As requested in the [Advent of Code FAQ][aoc-copying], puzzle inputs belong
in local files. If an older script expects a file such as `input.txt` or
`input1.txt`, download your own input from the puzzle page and save it under
that name in the day directory.

## Start a new puzzle

From the repository root, run the generator with the year and day:

```sh
uv run --locked python aux/new_day.py 2026 2
```

This copies `aux/template.py` to `2026/day02/main.py` and creates an empty local
`2026/day02/example.txt`. Running it again leaves existing files untouched.

The template gets the year and day from the directory names. For each puzzle,
edit `parsing()`, `part1()`, and `part2()`. Both parts receive the same parsed
input and return their answers.

To try a local example, fill in `2026/day02/example.txt` and run:

```sh
uv run --locked python 2026/day02/main.py --example
```

`--example` reads `example.txt` from the day directory. To use a different local
file, pass `--input PATH` with an absolute path or a path relative to the day
directory. Both options work offline. For the personal input, run:

```sh
uv run --locked python 2026/day02/main.py
```

The script reads `input1.txt` from the day directory if present. Otherwise,
[`aocd`][aoc-data] gets the input and the script saves it there. For downloads,
set `AOC_SESSION` or put your Advent of Code session cookie in
`~/.config/aocd/token`. Keep the cookie and any downloaded inputs or copied
examples out of Git.

## Some useful tools or interesting references

- [Eric Wastl - Advent of Code: Behind the Scenes][YT] (on YouTube)
- [Advent-of-Code-Charts][aoc-charts] (Browser add-on for very nice private
    leaderboard charts)
- [Advent-of-Code-Data][aoc-data] (useful Python module to download the
    puzzle input by a simple import statement)


[aoc]: https://adventofcode.com/
[aoc-copying]: https://adventofcode.com/about#faq_copying
[YT]: https://youtu.be/_oNOTknRTSU?si=dBQzvb_zRTchN-G8
[aoc-charts]: https://github.com/jeroenheijmans/advent-of-code-charts
[aoc-data]: https://github.com/wimglenn/advent-of-code-data
[uv]: https://docs.astral.sh/uv/getting-started/installation/
