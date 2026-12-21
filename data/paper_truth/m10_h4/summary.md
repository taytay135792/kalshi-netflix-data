# Truth Social weekly paper market-making - 10-minute version, faster-adapting model (half-life 4 days)

_Updated 2026-12-21 22:37 UTC. Paper only: nothing is traded._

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
- Count check vs Kalshi daily settlements: feed count off on 2026-12-19 (feed 10, Kalshi 12) (2026-12-18: feed 10, Kalshi 10; 2026-12-19: feed 10, Kalshi 12; 2026-12-20: feed 27, Kalshi 27)
- Posts in the last 30 min: 5
- Feed delay (2-minute poller): 83 posts: median 1.8 min, 90th pct 2.9 min, max 11.5 min
- Feed delay (10-minute poller): 83 posts: median 6.7 min, 90th pct 10.4 min, max 18.3 min
- Posts known to the model: 12065 (latest 2026-12-21 17:28:05.300000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 35 | 0.010 | 0.04 | 0.025 | - | - | 0.02/0.04 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 160+ | 35 | 0.007 | 0.11 | 0.059 | - | - | 0.1/0.11 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 80-99 | 35 | 0.378 | 0.28 | 0.329 | - | - | 0.26/0.34 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 60-79 | 35 | 0.172 | 0.21 | 0.191 | - | - | 0.18/0.2 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 140-159 | 35 | 0.031 | 0.07 | 0.051 | - | - | 0.04/0.06 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 120-139 | 35 | 0.115 | 0.12 | 0.118 | - | - | 0.11/0.12 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 100-119 | 35 | 0.286 | 0.19 | 0.238 | - | - | 0.18/0.19 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
