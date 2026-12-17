"""Write one original inspired-by Libre kitchen perfume recipe."""

import os

LINES = [
    "Lavender Over Citrus — my original inspired-by Libre blend (not the proprietary formula), for one 10.0 g bottle.",
    "Use skin-safe fragrance oils and a 0.01 g scale. Perfumer's alcohol: 8.50 g.",
    "Top: lavender 0.20 g, mandarin 0.20 g, blackcurrant 0.10 g, petitgrain 0.10 g.",
    "Heart: lavender 0.10 g, orange blossom 0.25 g, jasmine 0.15 g.",
    "Base: musk 0.15 g, vanilla 0.10 g, cedar 0.10 g, ambergris accord 0.05 g.",
    "Mix: put the alcohol in a clean 15 ml dark spray bottle. Add base, then heart, then top oils; cap and swirl 1 minute.",
    "Macerate: rest in a dark cupboard 14 days, swirling daily for the first week. Then spray lightly; it softens as it settles.",
    "Patch test: dab a little inside one elbow, wait 24 hours, and do not use it if you get itching, redness or burning.",
]

TEXT = "\n".join(LINES)

assert 1 <= len(TEXT) <= 800, len(TEXT)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(TEXT + "\n")


if __name__ == "__main__":
    main()
