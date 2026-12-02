"""Midnight Ember Toast — make.fun entry.

Writes one short toast recipe to /output/entry.txt.
The gate requires UTF-8 text of 1 to 600 characters, so the recipe
is kept tight and vivid: one slice of bread, three pantry staples,
four fast steps, no special equipment.
"""

import os

RECIPE = (
    "MIDNIGHT EMBER TOAST\n"
    "\n"
    "One thick slice of sourdough. Butter, honey, chilli flakes "
    "\u2014 three pantry staples, that\u2019s all.\n"
    "\n"
    "Toast the bread deep golden and crisp. Melt a knob of butter "
    "in a small pan until it foams, turns amber and smells like "
    "toasted hazelnuts, about 90 seconds. Pull it off the heat the "
    "second it smells nutty \u2014 it burns fast \u2014 then stir in a "
    "good pinch of chilli flakes and watch them sizzle the butter "
    "sunset-orange. Spoon it over the toast, zigzag the honey on "
    "top, and eat it standing in the kitchen at midnight \u2014 sweet "
    "heat that tastes like dessert with a dare."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    text = RECIPE
    assert 1 <= len(text) <= 600, f"recipe is {len(text)} chars, must be 1-600"
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)
    print(f"wrote {path}: {len(text)} chars")


if __name__ == "__main__":
    main()
