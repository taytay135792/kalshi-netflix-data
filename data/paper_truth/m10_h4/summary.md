# Truth Social weekly paper market-making - 10-minute version, faster-adapting model (half-life 4 days)

_Updated 2026-12-21 04:46 UTC. Paper only: nothing is traded._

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
- Count check vs Kalshi daily settlements: feed count off on 2026-12-19 (feed 10, Kalshi 12) (2026-12-17: feed 11, Kalshi 11; 2026-12-18: feed 10, Kalshi 10; 2026-12-19: feed 10, Kalshi 12)
- Posts in the last 30 min: 4
- Feed delay (2-minute poller): 75 posts: median 1.8 min, 90th pct 2.9 min, max 11.5 min
- Feed delay (10-minute poller): 75 posts: median 6.5 min, 90th pct 10.4 min, max 18.3 min
- Posts known to the model: 12057 (latest 2026-12-20 23:41:15.161000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 27 | 0.080 | 0.07 | 0.075 | - | - | 0.06/0.09 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 160+ | 27 | 0.000 | 0.14 | 0.070 | - | - | 0.14/0.15 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 80-99 | 27 | 0.365 | 0.22 | 0.292 | - | - | 0.21/0.22 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 60-79 | 27 | 0.395 | 0.25 | 0.323 | - | - | 0.18/0.19 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 140-159 | 27 | 0.003 | 0.08 | 0.042 | - | - | 0.08/0.11 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 120-139 | 27 | 0.026 | 0.14 | 0.083 | - | - | 0.13/0.15 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 100-119 | 27 | 0.130 | 0.19 | 0.160 | - | - | 0.15/0.19 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
