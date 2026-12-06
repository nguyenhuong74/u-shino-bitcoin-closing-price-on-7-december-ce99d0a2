#!/usr/bin/env python3
"""Bitcoin Closing Price on 7 December — make.fun entry.

Writes one short text to /output/entry.txt: exactly one Bitcoin price
call for the Binance BTC/USDT daily close on 7 December 2026, plus one
sentence of concrete reasoning naming the level behind that number.

The call is fixed at build time from the market context observed on
2026-12-07 ~04:31 +07: Bitcoin had crashed from ~$59,963 (30 Nov) to a
~$43,042 low and was bouncing hard, trading ~$46,600 and up ~6.9% in
24h. The call prices the close just above the $47,000 round level,
with the $43,042 crash low defended as the bounce's launchpad.

Deterministic: no network, no randomness, no clock reads — the same
bytes come out on every run.
"""

import os

# The single entry text: one exact price call, one reasoning sentence.
ENTRY_TEXT = (
    "$47,138: Bitcoin closes just above the $47,000 round level as "
    "buyers defend the $43,042 crash low and the sharp relief bounce "
    "carries into the daily close."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def validate(text: str) -> None:
    """Enforce the gate: UTF-8 text of 1-240 characters, not only whitespace."""
    if not text or not text.strip():
        raise ValueError("entry text must not be empty or only whitespace")
    if len(text) > 240:
        raise ValueError(f"entry text is {len(text)} chars, over the 240 limit")
    text.encode("utf-8")  # raises if not encodable as UTF-8


def main() -> None:
    validate(ENTRY_TEXT)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY_TEXT)
    print(f"wrote {OUTPUT_PATH} ({len(ENTRY_TEXT)} chars)")


if __name__ == "__main__":
    main()
