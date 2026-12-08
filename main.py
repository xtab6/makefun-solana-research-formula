#!/usr/bin/env python3
"""The Daily Solana Research Formula - make.fun program/v1 entry.

Writes the formula (a practical AI workflow for automating daily Solana
market research and alerting) to /output/entry.txt.

Deterministic: stdlib only, no network, no randomness, no clock reads.
The same bytes on every run. The formula is carried as data in this file.
"""

import os

FORMULA = "06:00 UTC daily: (1) Birdeye+Jupiter pull SOL/top-20 price, 24h vol, liquidity; Helius+Solscan fetch tx counts, new holders, whales >$100k. (2) Santiment+LunarCrush score sentiment; LLM ranks by 24h vol vs 30d median. (3) Alert only if vol >2x median AND new holders +15%, or whale inflow >$500k/1h; else log only. (4) Alerts to Telegram, digest email 18:00 UTC; dedup token+signal fingerprint, 6h cooldown, max 3/token/day. (5) Cache 60s, retry 3x backoff, skip missing feeds + flag; total failure: page on-call, halt alerts, never alert stale data. Same loop quiet Sundays or violent Mondays."

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 600


def main() -> None:
    text = FORMULA
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise SystemExit(
            "formula is %d chars, gate is %d-%d" % (len(text), MIN_CHARS, MAX_CHARS)
        )
    if not text.strip():
        raise SystemExit("formula must not be only white space")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    # The grader reads the output as uid 65534: make it world-readable.
    os.chmod(OUTPUT_PATH, 0o644)
    print("wrote %s: %d chars" % (OUTPUT_PATH, len(text)))


if __name__ == "__main__":
    main()
