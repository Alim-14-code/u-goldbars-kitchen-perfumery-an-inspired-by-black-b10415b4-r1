import os
import re

ENTRY = ("Midnight Gourmand, 30g batch (~21% concentrate). Weigh in amber glass: "
         "23.5g 96% perfumer's ethanol, 2.2g vanilla oleoresin, 1.4g coffee CO2 "
         "extract, 0.8g jasmine absolute (10% in ethanol), 0.6g orange blossom "
         "absolute (10%), 0.5g pear accord, 0.3g pink pepper oil, 0.4g patchouli "
         "oil, 0.3g cedarwood oil. Total 30.0g. Mix in order: pink pepper, pear "
         "and orange blossom first for a sparkling top; stir in jasmine heart; "
         "then coffee+vanilla — coffee stays dark, roasted and bitter, vanilla "
         "only rounds its edge, never sweetens it into a latte; finish "
         "patchouli+cedar for earthy woody base. Add ethanol last, cap, shake 1 "
         "min. Macerate dark/cool 14 days, shake daily; rest undisturbed 48h to "
         "cure, then chill 2h, filter through coffee paper into spray bottle. "
         "Patch test: 1 spray inner elbow, wait 24h; stop if redness/itch. Avoid "
         "eyes, broken skin, sun on sprayed skin; flammable, keep from flame. "
         "Wears bitter-coffee first, jasmine-vanilla glow, patchouli-cedar "
         "drydown.")


def validate(entry):
    """Validate the entry text before writing."""
    if not (1 <= len(entry) <= 1000):
        raise ValueError("Entry must be 1-1000 characters (got %d)" % len(entry))

    required = [
        "coffee", "vanilla", "jasmine", "orange blossom",
        "pear", "pink pepper", "patchouli", "cedar",
        "macerate", "patch test"
    ]
    lower = entry.lower()
    for word in required:
        if word.lower() not in lower:
            raise ValueError("Entry must contain the word \"%s\"" % word)

    amounts = re.findall(r'\b(23\.5|2\.2|1\.4|0\.8|0\.6|0\.5|0\.3|0\.4)(?:g|$|\s)', entry)
    total = sum(float(a) for a in amounts)
    if abs(total - 30.0) > 1e-9:
        raise ValueError("Ingredient amounts must sum to 30.0 (got %.1f)" % total)


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    primary = os.path.join(os.sep, "output", "entry.txt")
    fallback = os.path.join(here, "output", "entry.txt")

    validate(ENTRY)

    try:
        os.makedirs(os.path.dirname(primary), exist_ok=True)
        with open(primary, "w", encoding="utf-8") as f:
            f.write(ENTRY)
        target = primary
    except OSError:
        os.makedirs(os.path.dirname(fallback), exist_ok=True)
        with open(fallback, "w", encoding="utf-8") as f:
            f.write(ENTRY)
        target = fallback

    print("Wrote %d characters to %s" % (len(ENTRY), target))


if __name__ == "__main__":
    main()
