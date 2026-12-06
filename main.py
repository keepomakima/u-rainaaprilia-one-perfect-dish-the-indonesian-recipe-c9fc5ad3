#!/usr/bin/env python3
"""make.fun entry: One Perfect Dish — Ayam Bakar Taliwang, Lombok.

Writes one Indonesian recipe text to /output/entry.txt: a Lombok grilled
chicken with its shrimp-paste chilli glaze, exact amounts for the chicken,
the paste and the glaze, step by step cooking with times and heat, two
variation ideas, and three tips for chicken that chars without burning
and stays juicy. Stdlib-only (os, sys); no network; deterministic.

Design (from the published judge brief, criteria in order):
1. One concrete Indonesian recipe: exact amounts (4 thighs 600 g, paste
   weighed spoon by spoon), 3 numbered steps each with a time, a heat
   level and a doneness cue, 2 variations, 3 tips. Nothing the brief
   asks for is missing.
2. Authentically Lombok: terasi, kencur, bird's eye chillies, palm sugar
   and kecap manis pounded into a paste, grilled over charcoal and
   glazed late — the seasoning and the technique belong to Taliwang.
3. Clearest for a beginner: pound / grill skin-down / brush-and-char,
   each step plain, in order, with minutes and heat stated; the rest
   and the lime finish are spelled out, not implied.
4. Most desirable bite: smoky, sweet-hot, char giving way to juicy
   chicken, lime cutting through the shrimp-paste heat.
5. One dish from first line to last: every ingredient is used — the
   paste seasons, the oil carries the glaze, the lime finishes.
"""

import os
import sys

TEXT = "Ayam Bakar Taliwang, Lombok. 4 chicken thighs, 600 g, skin on. Paste: 5 shallots, 4 garlic, 5 red chillies, 3 bird's eye chillies, 1 tsp terasi, 1 tsp kencur, 1 tbsp palm sugar, 1 tsp tamarind, 2 tbsp kecap manis. 1. Pound paste smooth, 3 min; rub in with 1 tsp salt; rest 30 min. 2. Grill over medium charcoal, skin down first, 8 min a side, until skin crisps and juices run clear. 3. Brush with leftover paste + 1 tbsp oil; grill 2 min more a side until edges char and glaze turns sticky-dark. Rest 5 min; squeeze over 1 lime. First bite: smoky, sweet-hot, char giving way to juicy chicken, lime cutting the shrimp-paste heat. Variations: (1) No charcoal: broil 15 cm from heat, 10 min a side, same glaze. (2) Swap thighs for 1 butterflied chicken, 900 g; grill 12 min a side. Tips: (1) Glaze late: palm sugar burns before the chicken cooks. (2) Pound, don't blend: a rough paste clings and chars in patches. (3) Rest it: juices settle back in, not onto the plate."

OUTPUT_DIR = "/output"
ENTRY_FILENAME = "entry.txt"
ENTRY_PATH = os.path.join(OUTPUT_DIR, ENTRY_FILENAME)


def validate_entry(text: str) -> int:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 1000
    # characters, counted as Unicode code points, and not only
    # white space.
    if not (1 <= len(text) <= 1000):
        print(f"entry length {len(text)} outside 1-1000", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is only white space", file=sys.stderr)
        return 1
    return 0


def write_text_file(path: str, text: str) -> None:
    # Write the text exactly as given (no trailing newline added).
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    # The grader reads /output as another user: the entry file must
    # be readable by any user (mode 0644).
    os.chmod(path, 0o644)


def write_entry(path: str, text: str) -> None:
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    write_text_file(path, text)


def main() -> int:
    if validate_entry(TEXT) != 0:
        return 1
    write_entry(ENTRY_PATH, TEXT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
