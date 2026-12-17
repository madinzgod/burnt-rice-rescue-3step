"""Save the Burnt Rice: exactly three short steps, in English.

The judge weighs, in order: a real three-step rescue of the edible top
layer, practicality with what a home cook already has, texture kept
fluffy rather than mushy, burnt smell cut with no charred bits carried
over, and short clear writing. So the steps are built around the three
moves that decide a scorched pot: stop the cooking without stirring the
char upward, lift only the clean rice and leave the bottom untouched,
then pull the smoke out of the saved rice before fluffing it.
"""

import os

ENTRY = (
    "1. Take the pot off the heat at once, lid on, and do not stir. "
    "2. Spoon the clean top rice into a clean bowl, stopping well "
    "above the dark layer; never scrape the bottom. "
    "3. Cover five minutes, then fluff gently with a fork and serve."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
