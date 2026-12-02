"""matyi's solutions for https://adventofcode.com/"""

import json
import logging
import os
import runpy
import subprocess
import sys
import time
from argparse import ArgumentParser
from datetime import datetime
from pathlib import Path

import aocd
from aocd.models import Puzzle
from aocd.utils import AOC_TZ
from watchdog.events import FileSystemEventHandler
from watchdog.observers import Observer

from solutions.util import parse_extra_context
from solutions.util import split_trailing_comments


here = Path(__file__).parent


class SolutionFileHandler(FileSystemEventHandler):
    """Handler for solution file changes."""

    def __init__(self, file_path, run_func):
        self.file_path = file_path
        self.run_func = run_func
        self.last_modified = time.time()

    def on_modified(self, event):
        if event.src_path == str(self.file_path):
            # Debounce: only run if at least 0.5 seconds have passed
            current_time = time.time()
            if current_time - self.last_modified > 0.5:
                self.last_modified = current_time
                print(f"\n{'=' * 60}")
                print(f"File changed: {self.file_path.name}")
                print(f"{'=' * 60}\n")
                self.run_func()


def run_solution(args, mod_name, puzzle=None):
    """Run the solution module."""
    sys.modules.pop(mod_name, None)
    if puzzle:
        print(f"--- {args.year} Day {args.day}: {puzzle.title} ---")
    print(mod_name)
    try:
        runpy.run_module(mod_name, run_name="__main__")
    except Exception as e:
        print(f"Error running solution: {e}", file=sys.stderr)
        import traceback

        traceback.print_exc()


def run_tests(args, mod_name, test_files):
    """Run the solution against test files."""
    puzzle = Puzzle(args.year, args.day)
    for test_path in sorted(test_files):
        print(f"\n(using data from {test_path})")
        print(f"--- {args.year} Day {args.day}: {puzzle.title} ---")
        lines = test_path.read_text().splitlines()
        aocd.data = "\n".join(lines[:-2])
        aocd.extra = parse_extra_context(split_trailing_comments(lines))
        print(mod_name)
        sys.modules.pop(mod_name, None)
        try:
            runpy.run_module(mod_name, run_name="__main__")
        except Exception as e:
            print(f"Error running solution: {e}", file=sys.stderr)
            import traceback

            traceback.print_exc()
    print()


def run_one():
    parser = ArgumentParser(description=__doc__)
    aoc_now = datetime.now(tz=AOC_TZ)
    days = range(1, 26)
    years = range(2015, aoc_now.year + int(aoc_now.month == 12))
    parser.add_argument(
        "day",
        nargs="?",
        type=int,
        default=min(aoc_now.day, 25) if aoc_now.month == 12 else 1,
        help="1-25 (default: %(default)s)",
    )
    parser.add_argument(
        "year",
        nargs="?",
        type=int,
        default=years[-1],
        help="2015-%(default)s (default: %(default)s)",
    )
    parser.add_argument(
        "-u", "--user", choices=["github", "twitter", "reddit", "google"]
    )
    group = parser.add_mutually_exclusive_group()
    group.add_argument(
        "-d", "--data", help="string or file to monkeypatch in aocd.data"
    )
    group.add_argument(
        "-t", "--test", help="use the example data (if any)", action="store_true"
    )
    parser.add_argument(
        "-w", "--watch", help="watch for file changes and rerun", action="store_true"
    )
    log_levels = "DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"
    parser.add_argument("--log-level", type=str.upper, choices=log_levels)
    args = parser.parse_args()
    if args.day in years and args.year in days:
        args.day, args.year = args.year, args.day
    if args.log_level:
        level_int = getattr(logging, args.log_level)
        logging.basicConfig(format="%(message)s", level=level_int)
    mod_name = f"solutions.aoc{args.year}.q{args.day:02d}"
    solution_file = here / f"aoc{args.year}" / f"q{args.day:02d}.py"

    if args.user is not None:
        users = json.loads(Path("~/.config/aocd/tokens.json").expanduser().read_text())
        [token] = [v for k, v in users.items() if k.startswith(args.user)]
        os.environ["AOC_SESSION"] = token
    if args.data is not None:
        if args.data.endswith("txt"):
            path = Path(args.data)
            if path.is_file():
                txt = path.read_text()
                if "tests" in path.parts:
                    args.data = "\n".join(txt.splitlines()[:-2])
                else:
                    args.data = txt
        aocd.data = args.data

    # Determine if we're in test mode
    test_mode = args.test
    test_dir = None
    test_files = []

    if test_mode:
        test_dir = here.parent / "tests" / f"{args.year}" / f"{args.day:02d}"
        test_files = list(test_dir.glob("*.txt"))
        if not test_files:
            sys.exit(f"no test files found at {test_dir}")

    # Handle watch mode
    if args.watch:
        if not solution_file.exists():
            sys.exit(f"Solution file not found: {solution_file}")

        watch_msg = f"Watching {solution_file} for changes (press Ctrl+C to stop)..."
        if test_mode:
            watch_msg += f"\nRunning against {len(test_files)} test file(s)"
        print(watch_msg + "\n")

        def run_func():
            if test_mode:
                run_tests(args, mod_name, test_files)
            else:
                puzzle = Puzzle(args.year, args.day)
                run_solution(args, mod_name, puzzle)

        # Run once initially
        run_func()

        # Set up file watcher
        event_handler = SolutionFileHandler(solution_file, run_func)
        observer = Observer()
        observer.schedule(event_handler, str(solution_file.parent), recursive=False)
        observer.start()

        try:
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            observer.stop()
            print("\nStopped watching.")
        observer.join()
        return

    # Non-watch mode execution
    if test_mode:
        run_tests(args, mod_name, test_files)
    else:
        puzzle = Puzzle(args.year, args.day)
        print(f"--- {args.year} Day {args.day}: {puzzle.title} ---")
        print(mod_name)
        runpy.run_module(mod_name, run_name="__main__")


def speedhack():
    here = Path(__file__).parent
    aoc_now = datetime.now(tz=AOC_TZ)
    # aoc_now = datetime.strptime("2021-12-01","%Y-%m-%d")
    if aoc_now.month != 12:
        print(aoc_now)
        sys.exit("It's not December yet")
    year = aoc_now.year
    day = aoc_now.day
    test_dir = here.parent / "tests" / str(year) / str(day).zfill(2)
    examples = sorted(test_dir.glob("*.txt"))
    puzzle = Puzzle(year, day)
    print(f"--- {year} Day {day}: {puzzle.title} ---")
    print(puzzle.url)
    if examples:
        print(f"{len(examples)} example(s) to test...")
        args = [sys.executable, "-m", "pytest", "-k", f"{year}/{day:02d}"]
        subprocess.check_call(args)
        # subprocess.check_call(args, cwd=Path("~/git/advent-of-code-wim").expanduser())
    args = [
        "aoc",
        "-y",
        str(year),
        "-d",
        str(day),
        "-u",
        "github",
        "-u",
        "google",
        "-r",
        "--timeout",
        "6000",
    ]
    print("\n" + " ".join(args))
    subprocess.check_call(args)


speedhack()
