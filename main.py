"""The Daily Solana Research Formula entry.

Writes the practical AI workflow formula to /output/entry.txt (falling
back to ./entry.txt when /output cannot be created). The formula runs a
daily loop at 06:00 UTC: named price, on-chain and sentiment sources,
a scored signal rule, Telegram alerting with dedup, and failure handling
that never alerts on stale data.

Pure Python standard library only. Deterministic: the same text is
written on every run.
"""

TEXT = (
    "Daily 06:00 UTC. 1) Prices: CoinGecko + Birdeye for SOL and the "
    "top-20 by volume. 2) On-chain: Helius webhooks + Solscan for whale "
    "wallets, new mints, and Jupiter DEX volume. 3) Sentiment: X lists + "
    "LunarCrush. 4) Score each token on momentum + volume z-score + "
    "whale flow; alert only when 2+ signals agree and z>2. Route alerts "
    "to Telegram with mint, reason, and numbers; dedupe by mint with a "
    "24h cooldown. On any API failure retry 3x with backoff, log the gap, "
    "and never alert on stale data. Respect rate limits with a token "
    "bucket; cap model spend at $5/day."
)

MIN_LEN = 1
MAX_LEN = 600

# Markers the formula must contain: a run time, a named source from each
# data class, the signal rule, the alert route, and the failure rule.
REQUIRED_MARKERS = ("06:00", "CoinGecko", "Helius", "z>2", "Telegram", "retry")


def validate(text: str) -> None:
    """Validate the formula against the bounty gate (1-600 chars)."""
    if not text.strip():
        raise ValueError("formula must not be blank")
    if len(text) < MIN_LEN or len(text) > MAX_LEN:
        raise ValueError(
            f"formula is {len(text)} chars, outside the {MIN_LEN}-{MAX_LEN} gate"
        )
    if any(ord(ch) < 32 and ch not in "\n\t" for ch in text):
        raise ValueError("formula holds a control character")
    missing = [m for m in REQUIRED_MARKERS if m not in text]
    if missing:
        raise ValueError(f"formula is missing markers: {missing}")
    steps = [n for n in ("1)", "2)", "3)", "4)") if n in text]
    if len(steps) != 4:
        raise ValueError("formula must lay out its daily loop in 4 ordered steps")


def write_entry(text: str) -> str:
    """Write the formula to /output/entry.txt, else ./entry.txt."""
    validate(text)
    out_dir = "/output"
    try:
        import os

        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        path = "entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)
    return path


def main() -> None:
    path = write_entry(TEXT)
    print(f"wrote {len(TEXT)} chars to {path}")


if __name__ == "__main__":
    main()
