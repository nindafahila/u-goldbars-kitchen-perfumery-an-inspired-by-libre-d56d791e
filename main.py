# Kitchen Perfumery: an original Libre-inspired blend recipe.
# Amounts are grams for one 10 g bottle; the formula is original,
# built from the lavender-orange blossom-vanilla family idea only.
import os

RECIPE_LINES = [
    "Libre-inspired kitchen perfume, one 10 g bottle (original blend)",
    "Top: lavender oil 0.60 g, mandarin oil 0.40 g, blackcurrant bud "
    "absolute 0.10 g, petitgrain oil 0.25 g.",
    "Heart: lavender absolute 0.35 g, orange blossom absolute 0.30 g, "
    "jasmine absolute 0.20 g.",
    "Base: synthetic musk 0.50 g, vanilla absolute 0.30 g, cedarwood "
    "oil 0.25 g, ambergris accord 0.15 g.",
    "Carrier: perfumer's alcohol 6.60 g. Total: 10.00 g.",
    "Mixing: stir base, heart, then top in a clean glass vial; add "
    "the alcohol, cap, and shake 30 seconds.",
    "Maceration: rest 14 days in a dark cupboard, shaking daily; "
    "rest 48 hours more, then decant into a spray bottle.",
    "Patch test: dab one drop inside the elbow, wait 24 hours, and "
    "stop if redness or itching appears.",
]


def main():
    # The grader reads entry.txt from the output directory.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write("\n".join(RECIPE_LINES) + "\n")
    os.chmod(path, 0o644)


main()
