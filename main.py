import os

ENTRY = """Kitchen Perfumery: Inspired-By Black Opium (10 g, ~15%)
Not the original; from public notes: coffee, vanilla, jasmine, orange blossom, pear, pink pepper, patchouli, cedar.

Weigh (0.01 g scale, cosmetic-grade accords):
Perfumer's alcohol 8.50 g
Vanilla 0.30 g; coffee 0.28 g
Jasmine 0.30 g; orange blossom 0.24 g
Pear 0.18 g; pink pepper 0.06 g
Patchouli 0.08 g; cedarwood 0.06 g
Fragrance 1.50 g + alcohol 8.50 g = 10.00 g.

Mix in a clean glass vial: alcohol, then base (vanilla, coffee, patchouli, cedar), heart (jasmine, orange blossom), top (pear, pink pepper). Cap, roll 1 minute; label date/ingredients.

Macerate dark/cool 14 days, rolling daily week one; cure 7 more. If cloudy, chill 24 h and paper-filter to a spray bottle.

Safety: never exceed supplier IFRA/skin limits; naturals may need less. Patch-test one drop inside elbow, wait 24-48 h; stop if red/itchy/burning. Never undiluted or on broken skin/eyes/children. Flammable. Pregnant/allergic: ask a clinician.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    with open(path, encoding="utf-8") as f:
        back = f.read()
    assert back == ENTRY
    assert 1 <= len(back) <= 1000, len(back)
    print(f"wrote {path} ({len(back)} chars)")


if __name__ == "__main__":
    main()
