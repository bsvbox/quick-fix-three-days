"""Write the one-line status entry to /output/entry.txt."""

import os

LINE = (
    "Day 3: quick fix complete ✅ The button was 2px off, so I rebuilt the "
    "design system, migrated 40 components, and renamed the button — it's "
    "now perfectly aligned in a product nobody recognizes."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
