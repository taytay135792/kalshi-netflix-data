# Truth Social weekly paper market-making - 10-minute version, faster-adapting model (half-life 4 days)

_Updated 2026-12-23 03:42 UTC. Paper only: nothing is traded._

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
- Posts in the last 30 min: 11
- Feed delay (2-minute poller): 94 posts: median 1.8 min, 90th pct 2.8 min, max 11.5 min
- Feed delay (10-minute poller): 98 posts: median 6.3 min, 90th pct 10.3 min, max 18.3 min
- Posts known to the model: 12080 (latest 2026-12-22 22:40:37.718000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 50 | 0.001 | 0.02 | 0.011 | - | - | 0.01/0.03 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 160+ | 50 | 0.002 | 0.06 | 0.031 | - | - | 0.06/0.09 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 80-99 | 50 | 0.453 | 0.31 | 0.381 | - | - | 0.29/0.32 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 60-79 | 50 | 0.169 | 0.2 | 0.184 | - | - | 0.2/0.22 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 140-159 | 50 | 0.015 | 0.05 | 0.033 | - | - | 0.02/0.05 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 120-139 | 50 | 0.081 | 0.13 | 0.105 | - | - | 0.11/0.13 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 100-119 | 50 | 0.279 | 0.23 | 0.254 | - | - | 0.22/0.25 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
