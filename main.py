import os

ENTRY = """Black Opium-inspired, 30.00g batch (~20% fragrance, about 35ml):
Perfumer's alcohol (190-proof) 24.00g
Vanilla absolute 1.20g
Black coffee CO2 extract 0.90g
Jasmine absolute 0.90g
Orange blossom absolute 0.70g
Patchouli essential oil 0.70g
Virginia cedarwood essential oil 0.70g
Pear accord, 10% in DPG 0.60g
Pink pepper essential oil 0.30g
Total 30.00g.
1) Weigh fragrance materials into clean amber glass on a 0.01g scale; add alcohol last.
2) Cap, swirl until clear; if cloudy, rest overnight, swirl again.
3) Macerate sealed, cool and dark, 4 weeks: shake daily week 1, then weekly. Coffee/vanilla deepen; pear/pink pepper sparkle on top, jasmine/orange blossom form the heart.
4) Chill 2 hours, filter through an unbleached coffee filter into a spray bottle; cure 1 more week.
Safety: flammable; keep from flames/children, never ingest. Patch-test one spray inside the elbow, wait 24-48 hours; stop if itching/redness. Avoid eyes, broken or freshly shaved skin.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
