"""Santal 33 at the Kitchen Table: a beginner's perfume recipe.

The gate caps entry.txt at 1000 characters. The recipe must name
grams for a 100 gram batch, give mixing and maceration steps, state
a curing time, and carry a clear patch-test warning.

Candidates considered:
1. An oil-based roll-on in fractionated coconut oil: forgiving for
   beginners, but ambroxan crystals dissolve poorly in oil and the
   leather/papyrus dryness reads muted.
2. A classic alcohol spray built only from whole essential oils:
   simple, yet iris and violet are hard to source as true oils and
   the result leans green rather than creamy-woody.
3. An alcohol spray using pre-diluted iris and violet materials
   plus ambroxan: closest to the sandalwood-cardamom-iris-violet-
   ambrox-leather-papyrus-cedar note list, still weighable on a
   kitchen scale, and every ingredient is a beginner supplier item.

Chosen: candidate 3. Proportions sum to exactly 100.0 g, with
sandalwood as the largest aromatic share, cedar and cypriol for the
dry papyrus-like wood, a small cardamom lift, and only 1 g of
leather accord so it stays wearable. Safety is explicit: patch
test, flammability, and checking supplier/IFRA limits.
"""

import os

ENTRY = """Santal-inspired spray, 100 g batch (not a clone)
Weigh into a glass bottle:
perfumer's alcohol 78 g; sandalwood oil 7 g; cedarwood oil 3 g;
ambroxan crystals 2.5 g; cypriol (papyrus-like) oil 2 g;
cardamom oil 1.5 g; orris/iris butter 10% dilution 3 g;
violet leaf 10% dilution 1 g; leather accord 1 g;
dipropylene glycol 1 g. Total: 100 g.
Method: warm the alcohol bottle in a bowl of warm (not hot) water,
add ambroxan and swirl until dissolved. Add the glycol, then the
woody oils, iris, violet, leather and finally cardamom, swirling
between each. Cap tightly.
Macerate 4 weeks in a cool, dark cupboard, shaking gently daily
for the first week. Cure 2 more weeks undisturbed, then filter
through a coffee filter into a spray bottle. It softens and turns
creamier with age.
Warning: flammable; keep from flames, eyes and children. Patch
test first: spray inner elbow, wait 24 hours, and do not use if
irritation occurs. Check each supplier's IFRA/skin-safe limits
before wearing.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
