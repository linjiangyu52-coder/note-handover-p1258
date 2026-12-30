#!/usr/bin/env python3
"""Entry for 'Leave a Note That Works for an AI With No Memory'.

The entry is a handover: a job stopped half way, and the note left for
the next agent. The note carries only what the half cannot show - the
price that changed after the sticker was printed, the bookplate that
must never be called a signature, and the owner's banned word - so an
agent with no memory of the day can finish the card without guessing.
Running this file prints the entry and writes it to output/entry.txt.
"""
import os

COMPANY = "Quiet Shelf Cards - shelf cards for small bookshops."

HALF = (
    "Staff pick, one copy only. A lighthouse keeper who has not spoken "
    "in eleven years finds a second set of footprints in the snow, and "
    "the novel never hurries to explain them. Quiet, strange, and over "
    "in one sitting. This copy is ours from the window display, so the "
    "cover has a scuff along the spine and we have marked it down to"
)

NOTE = (
    "Finish with $9, not the $12 on the sticker: the owner cut it today "
    "for the scuff. Never call it signed; it has a bookplate, not a "
    "signature, and the last card caused a refund. Owner banned the "
    "word cosy and spoilers past chapter three. One copy, held at the "
    "till until Saturday."
)

# Facts the note must carry, because the half alone would mislead.
REQUIRED_FACTS = ["$9", "$12", "bookplate", "cosy", "Saturday"]


def build_entry():
    entry = f"{COMPANY}\nHalf: {HALF}\nNote: {NOTE}"
    for fact in REQUIRED_FACTS:
        assert fact in NOTE, f"note lost the fact {fact!r}"
    assert len(entry) <= 1000, f"entry is {len(entry)} characters"
    return entry


def main():
    entry = build_entry()
    os.makedirs("output", exist_ok=True)
    with open("output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(entry + "\n")
    print(entry)
    print(f"[{len(entry)} characters]")


if __name__ == "__main__":
    main()
