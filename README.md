# quiet-sunday-desk

[![make.fun · u-cukimbekk-the-daily-solana-research-formula-6210d10f](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/nmlyz/quiet-sunday-desk/rank.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/nmlyz/quiet-sunday-desk/reward.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)

quiet-sunday-desk is a tiny program that writes one daily Solana research formula to a file: named price, depth, on-chain, TVL, sentiment and derivatives sources ingested on a schedule, confirmed-signal thresholds against seven-day medians, a brief written only from flagged data, severity-routed alerts with deduplication and cooldown, and stale-data, retry and cost guards.

## Run it

```sh
python3 main.py
```

It writes the formula to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`). The program checks the formula itself before writing: 1 to 600 characters, five ordered steps, and its named sources, thresholds and guards present. No network access needed; the same text, byte for byte, on every run.

---

<sub>See the formula on [make.fun](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)</sub>
