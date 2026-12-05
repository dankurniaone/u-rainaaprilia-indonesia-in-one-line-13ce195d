"""Indonesia in One Line.

Writes one line promoting Indonesia to /output/entry.txt.
Run: python3 main.py
"""

import os

LINE = (
    "At 4:47am on Mount Ijen, 200 miners haul 70 kilos of sulfur out of a "
    "crater of blue fire, then pour you coffee at the summit for a dollar."
)


def main() -> None:
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"Wrote {len(LINE)} characters to {out_path}")


if __name__ == "__main__":
    main()
