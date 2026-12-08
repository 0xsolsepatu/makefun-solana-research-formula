#!/usr/bin/env python3
"""Daily Solana Research Formula — make.fun entry.

Writes the competition entry (a practical AI workflow formula for
automating daily Solana market research and alerting) to
/output/entry.txt. The text is a fixed, deterministic string: no
network, no randomness, no environment input, so every run produces
byte-identical output.
"""

import os

ENTRY = (
    "DAILY SOLANA RESEARCH LOOP — 07:00 UTC cron. "
    "1) PULL: Helius webhooks (on-chain transfers), "
    "Birdeye (price/vol), Jupiter (quotes), DexScreener (new pairs), "
    "LunarCrush (social). "
    "2) SCORE 0-100: liquidity ≥$50k, 24h vol ≥$100k, "
    "holders +5%/day, dev-sell <10%. "
    "3) RANK: GPT-4o-mini ranks top 5 via strict JSON schema; "
    "drop rugs (mint/freeze authority on). "
    "4) ALERT Telegram: score ≥70 or SOL ±5%/1h; "
    "dedup mint+signal 6h, max 5/day, quiet 00:00-06:00 UTC "
    "unless SOL ±10%. "
    "5) FAIL-SAFE: 429→backoff 60s×3; missing feed→skip+log; "
    "cost cap $2/day; heartbeat 08:00 UTC, page on 2 missed runs."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {path}: {len(ENTRY)} chars, {len(ENTRY.encode())} bytes")


if __name__ == "__main__":
    main()
