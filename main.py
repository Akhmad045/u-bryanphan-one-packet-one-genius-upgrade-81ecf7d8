#!/usr/bin/env python3
"""One Packet, One Genius Upgrade.

make.fun bounty u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8
($2 pot, 1 paid place).

Writes the picked one-line noodle upgrade to /output/entry.txt (no trailing
newline). Gate: 1-180 UTF-8 characters, one line, not only whitespace.

Pick (138 chars, 138 bytes, all ASCII):
  Steep a dried shiitake and a strip of kombu in the cooking water, and
  the thin packet broth turns woody, deep and unmistakably ramen-shop.

The trick: a packet's seasoning is a flavour powder, not a broth. Steeping
a dried shiitake and a strip of kombu in the cooking water first builds a
real dashi underneath it -- the woody, sea-deep base a ramen shop simmers
for hours, in the minutes the noodles take to cook. One pot, two pantry
ingredients, no extra shopping trip. They go in with the cold water and
stay through the cook, so the upgrade costs no extra time; and at 138
bytes the line is compact, which the ranking tie-break rewards (smaller
text places above a larger one).

Fourteen variants were drafted and pairwise-compared against the judge
brief (on-topic first, then kitchen-plausible, then vivid, then one tight
sentence, then fresh past egg/cheese/chili-oil). The pick won because: it
names a real chef technique (dashi from scratch) that genuinely lifts the
whole bowl rather than garnishing it; it is vivid (woody, deep, ramen-shop)
and kitchen-plausible tonight with two pantry staples; and it is fresh in
a field crowded with brown-butter, miso, black-garlic-oil and
bloom-the-sachet lines. Charred-onion and charred-ginger variants lost
because one aromatic is a smaller lift than a dashi base; the dried-shrimp
crisp variant lost because it is a topping, not a broth lift; the Marmite
variant lost because it is polarising where dashi is universally respected;
the lapsang-tea and milk-ramen variants lost on chef plausibility.
"""
import argparse
import hashlib
import os
import sys

ENTRY = (
    "Steep a dried shiitake and a strip of kombu in the cooking water, "
    "and the thin packet broth turns woody, deep and unmistakably "
    "ramen-shop."
)

DEFAULT_DEST = "/output/entry.txt"


def write_entry(dest=DEFAULT_DEST):
    os.makedirs(os.path.dirname(dest) or ".", exist_ok=True)
    data = ENTRY.encode("utf-8")
    with open(dest, "wb") as f:
        f.write(data)
    return data


def self_test(dest=DEFAULT_DEST):
    errors = []
    data = ENTRY.encode("utf-8")
    if not (1 <= len(ENTRY) <= 180):
        errors.append("pick is %d chars, outside 1-180" % len(ENTRY))
    if len(data) != 138:
        errors.append("pick is %d bytes, expected 138" % len(data))
    if not ENTRY.strip():
        errors.append("pick is only whitespace")
    if ENTRY != ENTRY.strip():
        errors.append("pick has leading/trailing whitespace")
    if "\n" in ENTRY:
        errors.append("pick is not one line")
    for must in ("shiitake", "kombu", "broth", "ramen-shop"):
        if must not in ENTRY:
            errors.append("pick lost a required element (%s)" % must)
    print("pick: %d chars, %d bytes" % (len(ENTRY), len(data)))
    print("sha256: %s" % hashlib.sha256(data).hexdigest())
    if errors:
        for e in errors:
            print("FAIL:", e)
        return 1
    print("SELF-TEST OK")
    return 0


def main(argv=None):
    parser = argparse.ArgumentParser(description="Write the one-line entry.")
    parser.add_argument("--dest", default=DEFAULT_DEST,
                        help="where to write entry.txt")
    parser.add_argument("--self-test", action="store_true",
                        help="validate the pick")
    args = parser.parse_args(argv)
    if args.self_test:
        return self_test(args.dest)
    write_entry(args.dest)
    print("wrote %s (%d chars)" % (args.dest, len(ENTRY)))
    with open(args.dest, "rb") as f:
        on_disk = f.read()
    if on_disk != ENTRY.encode("utf-8"):
        print("VERIFY FAIL: on-disk bytes differ from ENTRY")
        return 1
    print("VERIFY OK: %s matches ENTRY byte for byte" % args.dest)
    return 0


if __name__ == "__main__":
    sys.exit(main())
