import os

ENTRY = """Twist: a two-rest 10ml rollerball - soak base+heart first, add bright top last so it stays fresh.
Carrier: 8.5ml jojoba or fractionated coconut.
Base, day 0: musk 6 drops, vanilla 5, cedar 4, blackberry 3; swirl into carrier.
Heart, day 0: jasmine 8, lily-of-the-valley 5, tuberose 4, freesia 4, rose 5, orchid 3, plum 3, violet 3; add to base, cap, rest dark 7 days, shake daily.
Top, day 7: pear 6, melon 4, magnolia 4, peach 4, mandarin 5, bergamot 5; add last, top up carrier to shoulder, rest another 7 days dark (14 total), shaking daily.
Use cosmetic fragrance oils only, not any proprietary formula; drops as written keep balance - floral heart leads, fruit sparkles, warm base lasts.
Patch test: one swipe inside elbow, wait 24h; stop if red/itchy. Label date; use within 6 months. Roll on pulse points, one pass each; reapply after 4-6 hours."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
