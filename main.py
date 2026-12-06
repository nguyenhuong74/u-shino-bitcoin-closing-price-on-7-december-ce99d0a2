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
import re

# The single entry text: one exact price call, one reasoning sentence.
ENTRY_TEXT = (
    "$47,138: Bitcoin closes just above the $47,000 round level as "
    "buyers defend the $43,042 crash low and the sharp relief bounce "
    "carries into the daily close."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

# A price call looks like "$47,138" — dollar sign, digits, comma groups.
PRICE_PATTERN = re.compile(r"\$\d{1,3}(?:,\d{3})+")


def leading_price_call(text: str) -> str | None:
    """Return the entry's leading price call (e.g. "$47,138"), or None if
    the text does not open with one. The reasoning sentence may mention
    other levels, but the call itself must be the first thing in the text."""
    match = PRICE_PATTERN.match(text)
    return match.group(0) if match else None


def count_sentences(text: str) -> int:
    """Return how many sentences the text holds (period-terminated)."""
    return len([s for s in text.split(".") if s.strip()])


def validate(text: str) -> None:
    """Enforce the gate: UTF-8 text of 1-240 characters, not only whitespace,
    holding exactly one price call and exactly one reasoning sentence."""
    if not text or not text.strip():
        raise ValueError("entry text must not be empty or only whitespace")
    if len(text) > 240:
        raise ValueError(f"entry text is {len(text)} chars, over the 240 limit")
    text.encode("utf-8")  # raises if not encodable as UTF-8
    prices = leading_price_call(text)
    if prices is None:
        raise ValueError("entry text must open with a single price call")
    sentences = count_sentences(text)
    if sentences != 1:
        raise ValueError(f"entry text holds {sentences} sentences, expected 1")


def write_entry(text: str, path: str = OUTPUT_PATH) -> int:
    """Validate and write the entry text, returning its character count."""
    validate(text)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    print(f"wrote {path} ({len(text)} chars)")
    return len(text)


def main(argv: list[str] | None = None) -> int:
    """Write the entry, or with --check only validate it (dry run).

    Returns 0 on success, 1 on a validation failure.
    """
    import sys

    args = list(sys.argv[1:] if argv is None else argv)
    try:
        validate(ENTRY_TEXT)
    except ValueError as exc:
        print(f"validation failed: {exc}")
        return 1
    if "--check" in args:
        print(f"check OK: {len(ENTRY_TEXT)} chars, call {leading_price_call(ENTRY_TEXT)}")
        return 0
    write_entry(ENTRY_TEXT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
