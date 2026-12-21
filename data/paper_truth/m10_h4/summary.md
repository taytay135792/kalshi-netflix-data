# Truth Social weekly paper market-making - 10-minute version, faster-adapting model (half-life 4 days)

_Updated 2026-12-21 15:57 UTC. Paper only: nothing is traded._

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
- Posts in the last 30 min: 0
- Feed delay (2-minute poller): 77 posts: median 1.8 min, 90th pct 2.9 min, max 11.5 min
- Feed delay (10-minute poller): 77 posts: median 6.3 min, 90th pct 10.4 min, max 18.3 min
- Posts known to the model: 12059 (latest 2026-12-21 09:30:45.801000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 29 | 0.022 | 0.02 | 0.021 | - | - | 0.01/0.02 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 160+ | 29 | 0.008 | 0.13 | 0.069 | - | - | 0.1/0.12 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 80-99 | 29 | 0.364 | 0.25 | 0.307 | - | - | 0.23/0.24 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 60-79 | 29 | 0.206 | 0.27 | 0.238 | - | - | 0.25/0.27 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 140-159 | 29 | 0.031 | 0.07 | 0.050 | - | - | 0.04/0.07 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 120-139 | 29 | 0.108 | 0.13 | 0.119 | - | - | 0.12/0.13 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 100-119 | 29 | 0.261 | 0.17 | 0.216 | - | - | 0.17/0.19 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
