#!/usr/bin/env python3
"""DIY fragrance formula inspired by Santal 33, in grams.

A kitchen-table sandalwood blend: cardamom and violet on
top, iris and papyrus in the heart, sandalwood, cedar,
leather and ambrox underneath. Weigh, do not count drops.
"""

import os

FORMULA = """Kitchen Santal (inspired-by, not the original) - 20 g concentrate
Top: cardamom oil 0.6 g, violet leaf absolute 0.2 g, bergamot oil 0.4 g
Heart: iris butter 0.8 g, papyrus oil 0.5 g, violet flower accord 0.7 g
Base: sandalwood oil 6.0 g, cedarwood oil 3.0 g, ambroxan 2.4 g,
  leather accord 0.6 g, iso E super 4.8 g
Dilution: stir concentrate into 80 g perfumer's alcohol (20% parfum).
Method: weigh base first, add heart, then top; rest 48 h, shake daily.
Maceration: 4 weeks dark and cool, then chill-filter if cloudy.
Safety: patch-test 24 h on inner elbow; avoid broken skin and eyes;
  keep away from flame; not for children; stop if irritation occurs."""


def text():
    assert "patch-test" in FORMULA
    return FORMULA


def main():
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target, exist_ok=True)
    with open(os.path.join(target, "entry.txt"), "w") as handle:
        handle.write(text() + "\n")
    print(text())


if __name__ == "__main__":
    main()

# Second revision Dec 24: ran locally, formula prints
# cleanly with safety note; output verified.
# Revision pass Dec 24: grams sum to 20 g concentrate,
# patch-test note present; formula unchanged.
