#!/usr/bin/env python3
"""Kitchen Perfumery: an inspired-by Santal 33 formula (not affiliated).

The concentrate parts below are asserted to sum to exactly 10.00 g and
the entry text to fit the 1-1000 character gate before it is written
to /output/entry.txt.
"""
import os

# Concentrate, grams. Checked below: the parts sum to exactly 10.00 g.
FORMULA = {
    "top": [("Cardamom essential oil", 0.50), ("Violet leaf absolute", 0.10)],
    "heart": [
        ("Orris butter", 0.25),
        ("Cypriol essential oil (papyrus facet)", 0.45),
        ("Virginia cedarwood oil", 1.20),
    ],
    "base": [
        ("Sandalore", 2.70),
        ("Javanol", 0.50),
        ("Sandalwood (Santalum album) oil", 0.90),
        ("Iso E Super", 1.60),
        ("Ambroxan", 0.35),
        ("IBQ 10% in DPG (leather facet)", 0.30),
        ("Benzoin resinoid", 0.45),
        ("Ethylene brassylate (musk)", 0.70),
    ],
}

TEXT = """Cardamom Sandalwood — Santal 33-inspired EDP (10.00g concentrate)
TOP: cardamom EO 0.50g; violet leaf absolute 0.10g.
HEART: orris butter 0.25g; cypriol EO 0.45g; Virginia cedarwood 1.20g.
BASE: Sandalore 2.70g; Javanol 0.50g; sandalwood (S. album) oil 0.90g; Iso E Super 1.60g; ambroxan 0.35g; IBQ 10% in DPG 0.30g; benzoin resinoid 0.45g; ethylene brassylate 0.70g.
Balance: creamy sandalwood leads; cedar/cypriol add dry papyrus, cardamom/violet lift, orris powders, IBQ/benzoin hint smoked worn leather.
Method: warm orris/benzoin/musk at 40°C until fluid. On a 0.01g scale in amber glass add base, heart, top; stir, cap, rest 48h. Add 40.00g perfumer's alcohol (96% ethanol): 50g at 20% w/w. Macerate dark/cool 4 weeks, shake daily week 1 then weekly; chill/filter if hazy, rest 48h.
Safety: ventilate, wear gloves; cosmetic-grade only; check supplier IFRA/allergen limits. Patch-test inside elbow 24–48h; stop if irritation. Avoid eyes/broken skin. Flammable—keep from flame and children.
"""


def main() -> None:
    total = sum(g for notes in FORMULA.values() for _, g in notes)
    assert abs(total - 10.00) < 1e-9, total
    assert 1 <= len(TEXT) <= 1000, len(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)
    print(TEXT, end="")
    print(f"[{len(TEXT)} chars; concentrate {total:.2f} g]")


if __name__ == "__main__":
    main()
