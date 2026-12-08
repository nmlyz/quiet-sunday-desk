#!/usr/bin/env python3
"""quiet-sunday-desk: one daily Solana research formula, written to one file.

The formula is fixed text: no network, no randomness and no clock reading,
so every run produces exactly the same bytes. It is checked against its
gate (1-600 characters, ordered steps, named sources and guards present)
before anything is written.
"""

import os
import sys

MAX_CHARS = 600

TEXT = """1) Daily 00:05UTC cron/Python: Pyth SOL/USD, Jupiter depth, Helius(whales≥$500k,errors), DefiLlama TVL, LunarCrush sentiment→Postgres(raw+ts).
2) 00:20 DuckDB vs7d median: flag |1h|≥3%+vol≥2×, Binance funding/OI z≥2.5, TVL−5%/d, TPS−30%, priority-fee×3.
3) Claude Sonnet briefs ONLY flagged JSON; numbers cite rows, else 'no signal'.
4) P1(move+vol/outage)→Telegram+PagerDuty, escalate unacked 15m; P2→08:00 Discord digest. Dedup asset+signal+day, 4h cooldown.
5) Stale>10m/missing=DEGRADED: no market alerts, ops ping. Retry 1/4/16m, rate buckets, $2/d cap, Healthchecks ping, dead-letter replay."""


def audit(text):
    """Return gate violations: 1-600 UTF-8 characters, not only whitespace,
    with every named source, threshold and guard still present."""
    violations = []
    if not 1 <= len(text) <= MAX_CHARS:
        violations.append("formula is outside the 1-600 character gate")
    if not text.strip():
        violations.append("formula is only white space")
    try:
        text.encode("utf-8").decode("utf-8")
    except UnicodeError:
        violations.append("formula is not valid UTF-8")
    required = (
        "Pyth", "Jupiter", "Helius", "DefiLlama", "LunarCrush", "Binance",
        "DuckDB", "Claude Sonnet", "≥3%", "vol≥2×", "z≥2.5",
        "Telegram+PagerDuty", "Discord digest", "Dedup", "4h cooldown",
        "DEGRADED", "Retry 1/4/16m", "dead-letter replay",
    )
    for term in required:
        if term not in text:
            violations.append(f"formula lost {term}")
    steps = [line[:2] for line in text.splitlines()]
    if steps != ["1)", "2)", "3)", "4)", "5)"]:
        violations.append("formula steps are not ordered 1 to 5")
    return violations


def main():
    violations = audit(TEXT)
    if violations:
        for violation in violations:
            print(violation, file=sys.stderr)
        return 1
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    payload = TEXT.encode("utf-8")
    with open(target, "wb") as handle:
        handle.write(payload)
    try:
        os.chmod(target, 0o644)
    except OSError:
        pass
    with open(target, "rb") as handle:
        if handle.read() != payload:
            raise OSError("written bytes differ from the formula")
    print(f"formula ready: {len(TEXT)} characters at {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
