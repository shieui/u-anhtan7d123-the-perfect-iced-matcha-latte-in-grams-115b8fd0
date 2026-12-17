#!/usr/bin/env python3
"""Write a short iced matcha latte recipe to /output/entry.txt."""

import os

# Quantities in grams for one glass. The matcha is whisked as a small,
# concentrated shot (4g to 50g water, a 1:12.5 ratio) so it layers over
# the milk instead of sinking, and the ice is weighed so the drink is
# cold without being diluted as it melts.
MATCHA_G = 4
WATER_G = 50
MILK_G = 170
SYRUP_G = 12
ICE_G = 120
WATER_C = 78


def build_recipe():
    ratio = WATER_G / MATCHA_G
    return (
        "Iced Matcha Latte (1 glass)\n"
        f"Sift {MATCHA_G}g ceremonial matcha into a bowl. Add {WATER_G}g "
        f"water at {WATER_C}°C; whisk fast in a W motion 20-30 seconds "
        "until smooth and foamy.\n"
        f"Fill a glass with {ICE_G}g ice, {MILK_G}g cold milk and "
        f"{SYRUP_G}g sugar syrup; stir once.\n"
        "Slowly pour the matcha over an ice cube so it layers on top. "
        "Stir before drinking.\n"
        f"Tip: {WATER_C}°C at 1:{ratio:g} matcha:water — boiling water "
        "turns matcha bitter, and a thinner shot sinks instead of "
        "layering.\n"
    )


def write_entry(recipe):
    """Write to /output/entry.txt, falling back to ./output locally.

    Only the file we create is chmodded (0644); /output itself is a
    root-owned mount point in the grader and must never be chmodded.
    """
    override = os.environ.get("OUTPUT_DIR")
    candidates = [override] if override else ["/output", "output"]
    last_error = None
    for directory in candidates:
        path = os.path.join(directory, "entry.txt")
        try:
            os.makedirs(directory, exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(recipe)
        except OSError as exc:  # e.g. /output not writable on a laptop
            last_error = exc
            continue
        os.chmod(path, 0o644)
        return path
    raise last_error


def main():
    recipe = build_recipe()
    if not 1 <= len(recipe) <= 500 or not recipe.strip():
        raise ValueError("recipe must be 1-500 characters of text")
    write_entry(recipe)


if __name__ == "__main__":
    main()
