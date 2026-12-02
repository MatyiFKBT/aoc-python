import sys


def parsed(raw):
    parsed.n_bytes = len(raw)
    parsed.n_lines = len(raw.splitlines())
    this_module = sys.modules[__name__]
    for name, f in vars(this_module).items():
        if (
            not name.startswith("_")
            and f is not parsed
            and getattr(f, "__module__", None) == this_module.__name__
        ):
            try:
                result = f(raw)
            except Exception:
                pass
            else:
                parsed.parser = f.__doc__ or f.__name__
                return result
    parsed.parser = "raw"
    return raw


def space_separated_numbers(data):
    return [int(n) for n in data.split()]


def comma_separated_numbers(data):
    return [int(n) for n in data.split(",")]


def comma_separated_text(data):
    if data.find(",") == -1:
        raise ValueError("No commas found")
    return [x.strip() for x in data.split(",")]


def newline_separated_text(data):
    if data.find("\n\n") == -1:
        raise ValueError("No double newlines found")
    # return a tuple of lines, first before the double newline, then after
    return tuple(part.strip().split("\n") for part in data.split("\n\n"))


def rows(data):
    return [x.strip() for x in data.splitlines()]


def lines(data):
    """lines of text"""
    return data.strip().splitlines()


def line_separated_numbers(data):
    """newline-separated integers"""
    return [int(line.strip()) for line in data.strip().splitlines()]


def grid(data):
    """2D character grid"""
    return [list(line) for line in data.strip().splitlines()]


def int_grid(data):
    """2D grid of single-digit integers"""
    return [[int(c) for c in line] for line in data.strip().splitlines()]


def paragraph_blocks(data):
    """paragraphs separated by blank lines"""
    return [block.strip() for block in data.strip().split("\n\n")]


def line_of_comma_separated_numbers(data):
    """single line of comma-separated integers"""
    if "\n" in data.strip():
        raise ValueError("Multiple lines found")
    return [int(n.strip()) for n in data.strip().split(",")]


def coordinate_pairs(data):
    """lines of 'x,y' coordinate pairs"""
    result = []
    for line in data.strip().splitlines():
        x, y = line.split(",")
        result.append((int(x.strip()), int(y.strip())))
    return result


def word_list(data):
    """newline-separated words"""
    return [line.strip() for line in data.strip().splitlines() if line.strip()]
