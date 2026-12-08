from pathlib import Path

FORMULA = (
    "06:00 UTC daily: 1) Birdeye 24h OHLCV + Jupiter swap volume for top 300 Solana mints; "
    "2) Helius enhanced txs for new pools >$50k liquidity and wallets >1% supply; "
    "3) Santiment social volume + LunarCrush engagement; "
    "4) score each mint: 24h volume up >50%, holders up >10%, social z-score >2; "
    "5) GPT-5 triages anomalies into a 5-line brief and 24h watchlist; "
    "6) Telegram alert on 2 of 3 signals with chart link, dedupe by mint, 6h cooldown, 10/day cap, rest to 08:00 digest; "
    "7) 40 req/s cap, $150/mo budget, 3 retries with backoff, log gaps, skip stale feeds, Slack page after 3 straight failures."
)

out = Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(FORMULA, encoding="utf-8")
print(len(FORMULA))
