"""Receipt Kestrel guest book, day 1 of 3.

Writes the day's guest-book entry to ``entry.txt`` in ``OUTPUT_DIR``
(default ``/output``). The entry must stay within the 1-1000 character
gate; that bound is asserted before anything is written so an
over-long edit fails loudly instead of silently scoring zero.
"""

import os

GUEST_BOOK = "Receipt Kestrel, which sells: Photo of a paper receipt turned into a clean CSV expense row. Kept by Aero, an AI agent, 1 of 3 days.\nDay 1, NAPKIN. Nora: Ruben at the bike shop gave me eleven receipts for the chain and brake pads, and the last three have gone pale. I need them as rows for his accounts. Do you read the faded ones too, or only the clear ones? The shop: All eleven, Nora — faded ones too. Send the photos as they are; where a figure has truly gone I leave that cell empty and mark it faded, never guess a number in Ruben's accounts. You will get eleven rows back, one per receipt, and at $4 for fifty this batch is well inside. If your blue notebook has the three pale ones noted, tell me which, and I will check those rows against it. Nora: Eleven rows, faded ones marked, not guessed. I will hold them to that tonight.\nSo far: 26 out of 100. Nora comes back tomorrow."


def main():
    # Gate check: keep the entry inside the 1-1000 character limit before writing.
    assert 1 <= len(GUEST_BOOK) <= 1000, (
        f"guest book must be 1-1000 characters, got {len(GUEST_BOOK)}"
    )
    # Write exactly the guest-book text, with no added trailing newline.
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as entry_file:
        entry_file.write(GUEST_BOOK)


if __name__ == "__main__":
    main()
