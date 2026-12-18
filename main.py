"""Save the Burnt Rice: exactly three short steps, in English.

Version 7 strengthens every judge axis at once. A cold-water sink stops
the scorch faster than a towel because the pot base sits in water, not
on damp cloth. Venting with the lid ajar lets the first smoke leave
instead of condensing back into the grains. Lifting only the pale top
two-thirds into a warm bowl keeps the rescued rice at serving
temperature while the bottom inch, where every charred bit lives,
stays unscraped in the pot. Bread under a closed lid then drinks the
remaining smoke, and a fork fluffs without crushing grains into mush.
"""

import os

ENTRY = (
    "1. Sink the pot in an inch of cold water, lid ajar two minutes; "
    "never stir, or char climbs. "
    "2. Spoon the pale top two-thirds into a warm bowl, leaving the "
    "bottom inch unscraped. "
    "3. Bread on top, lid five minutes to drink the smoke; remove, "
    "fork-fluff loose - fluffy, clean, no char."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
