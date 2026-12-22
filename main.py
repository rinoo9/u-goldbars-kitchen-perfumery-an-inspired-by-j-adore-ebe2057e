import os

ENTRY = """Golden Two-Rest J'adore-Inspired for beginners, 10 g bottle (18.4% perfume oils, rest perfumer's alcohol)
Base: musk 0.18 g, vanilla 0.10 g, cedar 0.06 g, blackberry 0.04 g.
Heart: jasmine 0.22 g, lily-of-the-valley 0.14 g, tuberose 0.12 g, freesia 0.10 g, rose 0.10 g, plum 0.08 g, orchid 0.06 g, violet 0.04 g.
Top: bergamot 0.12 g, pear 0.12 g, magnolia 0.10 g, mandarin 0.10 g, melon 0.08 g, peach 0.08 g.
Alcohol: 8.16 g perfumer's alcohol.
Mix the base into half the alcohol and rest it 24 hours, then stir in the heart oils one by one. Add the top notes last with the remaining alcohol, cap the bottle, and shake for 30 seconds.
Macerate 14 days in a dark cupboard, shaking daily for the first week; sniff on paper at day 7 and add 0.02 g bergamot only if it smells too sweet. Patch-test one drop inside the elbow and wait 24 hours; do not use on broken skin or near flame.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
