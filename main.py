#!/usr/bin/env python3
"""One Pan, One Perfect Omelette — a complete recipe as plain text.

The recipe: a golden brown-butter chive omelette, with exact amounts
for the eggs, fillings and extras, step-by-step cooking with times
and heat, two variation ideas, and three tips that keep it fluffy
and golden instead of rubbery. The program joins the recipe's
sections with blank lines and writes it to /output/entry.txt —
no trailing newline — so the file is byte for byte the recipe
itself. The gate wants UTF-8 text of 1 to 1000 characters, not
only white space; the checks below enforce that, plus that the
recipe really carries its two variations and its three tips.
"""

import argparse
import sys

TITLE = "Golden Brown-Butter Chive Omelette"

INGREDIENTS = (
    "Beat 3 large eggs with 1 tbsp cold water, 1/8 tsp fine salt and "
    "a pinch of white pepper for 30 seconds until pale and frothy."
)

METHOD = (
    "Melt 1 tbsp unsalted butter in a 20 cm non-stick pan over medium "
    "heat until it foams and smells nutty, about 1 minute. Pour in the "
    "eggs, stir gently with a spatula for 20 seconds, then let them set "
    "30 seconds. Scatter 2 tbsp grated Gruyere and 1 tbsp snipped "
    "chives over one half, fold in half, cook 20 seconds more on low "
    "heat, then slide onto a warm plate."
)

VARIATIONS = (
    "Variations: (1) Smoky mushroom and thyme, swap Gruyere for 3 tbsp "
    "sauteed mushrooms with a pinch of thyme. (2) Tomato, basil and "
    "mozzarella, add 3 tbsp diced tomato and torn basil with the cheese."
)

TIPS = (
    "Tips: (1) Cold water in the eggs makes steam that keeps the inside "
    "fluffy. (2) Medium heat, never high, so the outside turns golden "
    "instead of brown and rubbery. (3) Take it off the heat while the "
    "centre still looks slightly wet, it finishes cooking on the plate."
)

SECTIONS = [TITLE, INGREDIENTS, METHOD, VARIATIONS, TIPS]

DEFAULT_OUTPUT = "/output/entry.txt"

MIN_CHARS = 1
MAX_CHARS = 1000


def build_recipe():
    """Join the recipe's sections with blank lines between them."""
    return "\n\n".join(SECTIONS)


def validate(text):
    """The gate only accepts 1-1000 characters of real recipe text."""
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            "recipe must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(text))
        )
    if not text.strip():
        raise ValueError("recipe must not be only white space")
    if text != text.strip():
        raise ValueError("recipe must not have leading or trailing whitespace")
    if text.count("Variations:") != 1 or text.count("Tips:") != 1:
        raise ValueError("recipe must carry its variations and its tips")
    text.encode("utf-8")


def write_entry(text, path):
    """Write the recipe byte for byte, no trailing newline added."""
    validate(text)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    with open(path, "rb") as handle:
        written = handle.read()
    if written != text.encode("utf-8"):
        raise ValueError("entry file does not match the recipe byte for byte")


def main(argv):
    parser = argparse.ArgumentParser(
        description="Write the perfect omelette recipe to entry.txt."
    )
    parser.add_argument(
        "path",
        nargs="?",
        default=DEFAULT_OUTPUT,
        help="where to write the recipe (default: %(default)s)",
    )
    args = parser.parse_args(argv[1:])
    recipe = build_recipe()
    write_entry(recipe, args.path)
    sys.stdout.write(recipe + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
