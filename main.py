"""Midnight Pantry Rescue Recipe Cards."""

import os
import sys

CARDS = (
    "1. CRISPY SOY-EGG NOODLE PANCAKE (Savory | 8 min)\n"
    "Pantry: 70g instant noodles, 1 egg, 1 tbsp soy sauce, 1 tbsp oil.\n"
    "Steps: Boil noodles 2 min, drain, and toss with beaten egg and soy sauce. "
    "Pan-fry flat in hot oil 2 min per side until golden.\n"
    "Trick: Press with a spatula for 30 sec so edges crisp like a hashbrown.\n"
    "\n"
    "2. WARM PEANUT-OAT MUG CRUMBLE (Sweet | 3 min)\n"
    "Pantry: 40g rolled oats, 1 tbsp peanut butter, 1 tbsp sugar, 2 tbsp water.\n"
    "Steps: Stir oats, sugar, and water in a mug. Microwave 90 sec until thick, "
    "then swirl in peanut butter.\n"
    "Trick: A pinch of salt wakes up flat pantry sugar.\n"
    "\n"
    "3. SHAKEN COFFEE & OAT CREAM (Drink | 4 min)\n"
    "Pantry: 1 tsp instant coffee, 1 tbsp sugar, 15g oats, 120ml cold water.\n"
    "Steps: Soak oats in 90ml water 2 min and strain. Shake coffee, sugar, "
    "and 30ml water in a jar until frothy, then pour over oat milk.\n"
    "Trick: Shaking in a jam jar builds cafe foam with zero tools."
)


def validate_output(text: str) -> str:
    """Enforce <=950 chars, no URLs, and no consecutive blank lines."""
    if len(text) > 950:
        raise ValueError(f"Output exceeds 950 chars: {len(text)}")
    if "http://" in text or "https://" in text:
        raise ValueError("Output must not contain URLs")
    if "\n\n\n" in text:
        raise ValueError("Output must not contain consecutive blank lines")
    return text


def write_output(text: str) -> None:
    """Write entry output to MAKEFUN_OUTPUT_DIR or /output if it exists."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if not os.path.isdir(out_dir):
        return
    try:
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(text + "\n")
    except OSError:
        pass


def main() -> int:
    output = validate_output(CARDS)
    print(output)
    write_output(output)
    return 0


if __name__ == "__main__":
    sys.exit(main())
