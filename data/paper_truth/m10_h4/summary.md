# Truth Social weekly paper market-making - 10-minute version, faster-adapting model (half-life 4 days)

_Updated 2026-12-21 04:36 UTC. Paper only: nothing is traded._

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
- Posts in the last 30 min: 1
- Feed delay (2-minute poller): 71 posts: median 1.8 min, 90th pct 2.9 min, max 11.5 min
- Feed delay (10-minute poller): 71 posts: median 6.6 min, 90th pct 10.5 min, max 18.3 min
- Posts known to the model: 12053 (latest 2026-12-20 23:06:32.369000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 23 | 0.134 | 0.07 | 0.102 | - | - | 0.07/0.09 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 160+ | 23 | 0.000 | 0.14 | 0.070 | - | - | 0.13/0.14 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 80-99 | 23 | 0.316 | 0.24 | 0.278 | - | - | 0.22/0.24 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 60-79 | 23 | 0.431 | 0.25 | 0.340 | - | - | 0.19/0.21 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 140-159 | 23 | 0.002 | 0.08 | 0.041 | - | - | 0.09/0.11 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 120-139 | 23 | 0.018 | 0.11 | 0.064 | - | - | 0.12/0.13 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 100-119 | 23 | 0.098 | 0.15 | 0.124 | - | - | 0.15/0.19 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
