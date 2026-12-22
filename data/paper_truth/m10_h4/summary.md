# Truth Social weekly paper market-making - 10-minute version, faster-adapting model (half-life 4 days)

_Updated 2026-12-22 18:20 UTC. Paper only: nothing is traded._

Rules: bid fair-7c / offer fair+7c on every range; fair = half model, half last trade; no quotes for 30 min after a post; reduce-only after 85% of the week; 5 per fill, 25 per range.

## Settled weeks

**1 weeks, 115 contracts, P&L $29.50 (25.7c per contract), round trips 35%**
Backtest expectation (43 weeks, 10-minute version): +4.9c per contract, about $9 a week, 67% of weeks profitable, ~57% round trips. Expect live results to come in lower.

| week | result | fills | contracts | round trips | P&L |
|---|---|---|---|---|---|
| KXTRUTHSOCIAL-26DEC19 | <60 | 28 | 115 | 0.348 | $29.50 |

## Open positions (marked at current fair value)

None.

## Health

- Feed: last good poll 0.1 min ago (ok)
- Count check vs Kalshi daily settlements: feed count off on 2026-12-19 (feed 10, Kalshi 12) (2026-12-19: feed 10, Kalshi 12; 2026-12-20: feed 27, Kalshi 27; 2026-12-21: feed 8, Kalshi 8)
- Posts in the last 30 min: 0
- Feed delay (2-minute poller): 86 posts: median 1.8 min, 90th pct 2.9 min, max 11.5 min
- Feed delay (10-minute poller): 86 posts: median 6.6 min, 90th pct 10.4 min, max 18.3 min
- Posts known to the model: 12068 (latest 2026-12-22 12:31:03.700000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 38 | 0.026 | 0.05 | 0.038 | - | - | 0.03/0.05 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 160+ | 38 | 0.002 | 0.09 | 0.046 | - | - | 0.06/0.07 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 80-99 | 38 | 0.410 | 0.28 | 0.345 | - | - | 0.28/0.29 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 60-79 | 38 | 0.296 | 0.31 | 0.303 | - | - | 0.28/0.31 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 140-159 | 38 | 0.010 | 0.05 | 0.030 | - | - | 0.05/0.06 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 120-139 | 38 | 0.055 | 0.11 | 0.082 | - | - | 0.11/0.12 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 100-119 | 38 | 0.201 | 0.22 | 0.211 | - | - | 0.2/0.22 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
