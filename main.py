#!/usr/bin/env python3
"""Solana lowest-price call for the next 24 hours.

Writes a single predicted lowest SOL price (USD) for the next 24 hours,
plus a short reason, to /output/entry.txt.

The call is fixed and self-contained: no network access at runtime.
"""

import os

ENTRY = (
    "$57.82 — SOL's slide from $61.11 breaks the $58.54 24-hour low, "
    "and the next bids sit at the $56.43–$58.50 shelf from the "
    "December 6 washout."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY
    if not (1 <= len(text) <= 180):
        raise ValueError(f"entry must be 1-180 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    encoded = text.encode("utf-8")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as f:
        f.write(encoded)
    # Verify the written file round-trips byte-for-byte.
    with open(OUTPUT_PATH, "rb") as f:
        if f.read() != encoded:
            raise RuntimeError("written entry does not match expected bytes")
    print(text)


if __name__ == "__main__":
    main()
