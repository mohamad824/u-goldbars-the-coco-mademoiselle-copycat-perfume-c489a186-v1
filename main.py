"""Base-Up Mademoiselle: an inspired-by home perfume built upside down."""

RECIPE = """Base-Up Mademoiselle (10 ml spray, one afternoon)
You need: a glass spray bottle, dropper, 7 ml plain vodka, 1 ml distilled water, 2 drops glycerin, essential/fragrance oils.
The trick: build upside down, base first, so citrus goes in last and stays sparkling.
1. Base: in the bottle add patchouli 4 drops, vetiver 2, vanilla 3, white musk 5. Swirl 10 seconds.
2. Heart: add May rose 6 drops, jasmine 5, lychee 4 — lychee is the bridge, fruity enough to lift the flowers toward the citrus.
3. Top: add Sicilian orange 8 drops, bergamot 7.
4. Pour in alcohol, water, glycerin. Cap, shake 30 seconds until clear.
5. Rest overnight in a dark cupboard, shake, patch-test on your wrist. Too sharp? +2 drops white musk. Too soft? +2 bergamot. Use within 3 months."""


def main():
    assert 1 <= len(RECIPE) + 1 <= 800, len(RECIPE) + 1
    import os

    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(RECIPE + "\n")
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as fh:
            fh.write(RECIPE + "\n")
    print(RECIPE)
    print("chars:", len(RECIPE) + 1)


if __name__ == "__main__":
    main()
