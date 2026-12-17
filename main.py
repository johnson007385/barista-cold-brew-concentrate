"""The 3-Minute Barista Cold Brew Concentrate Formula.

Writes one crisp cold brew concentrate recipe (174 chars, gate 1-180):
exact grams and ratio, a grind cue, steep time, dilution, and one
pro secret against bitterness, in plain ordered steps.
"""
import os

ENTRY = (
    "Stir 100g coarse coffee (sea-salt grind) into 600g room-temp water; "
    "cover 16h, strain twice, chill. Dilute 1:2 water/milk. "
    "Secret: never squeeze grounds—bitter fines slip in."
)


def main() -> None:
    # Fail loudly here rather than emit a text the gate would reject:
    # the entry must be 1-180 characters and not only whitespace.
    if not 1 <= len(ENTRY) <= 180 or not ENTRY.strip():
        raise ValueError(f"entry text is {len(ENTRY)} chars, outside 1-180")
    os.makedirs("/output", exist_ok=True)
    # newline="" keeps the written bytes exactly ENTRY on every platform.
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
