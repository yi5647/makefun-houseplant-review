"""Your Houseplant Writes Your Performance Review — make.fun entry.

Writes one line (at most 200 characters) to /output/entry.txt:
an annual appraisal in flat corporate vocabulary, filed by a
plant that produced two new leaves despite its owner.
Revised: the verdict splits plant and owner in one breath.
"""
import os

ENTRY = (
    "Annual review: watering inconsistent, light placement "
    "negligent, yet I produced two new leaves; exceeds "
    "expectations, owner does not."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 200:
        raise ValueError("entry must be 1-200 characters")
    if "\n" in ENTRY:
        raise ValueError("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
