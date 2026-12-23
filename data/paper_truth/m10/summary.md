# Truth Social weekly paper market-making - 10-minute version

_Updated 2026-12-23 03:52 UTC. Paper only: nothing is traded._

Rules: bid fair-7c / offer fair+7c on every range; fair = half model, half last trade; no quotes for 30 min after a post; reduce-only after 85% of the week; 5 per fill, 25 per range.

## Settled weeks

**1 weeks, 179 contracts, P&L $-21.08 (-11.8c per contract), round trips 79%**
Backtest expectation (43 weeks, 10-minute version): +4.9c per contract, about $9 a week, 67% of weeks profitable, ~57% round trips. Expect live results to come in lower.

| week | result | fills | contracts | round trips | P&L |
|---|---|---|---|---|---|
| KXTRUTHSOCIAL-26DEC19 | <60 | 45 | 179 | 0.787 | $-21.08 |

## Open positions (marked at current fair value)

None.

## Health

- Feed: last good poll 0.0 min ago (ok)
- Count check vs Kalshi daily settlements: feed count off on 2026-12-19 (feed 10, Kalshi 12) (2026-12-19: feed 10, Kalshi 12; 2026-12-20: feed 27, Kalshi 27; 2026-12-21: feed 8, Kalshi 8)
- Posts in the last 30 min: 23
- Feed delay (2-minute poller): 108 posts: median 1.8 min, 90th pct 2.8 min, max 11.5 min
- Feed delay (10-minute poller): 110 posts: median 6.2 min, 90th pct 10.4 min, max 18.3 min
- Posts known to the model: 12092 (latest 2026-12-22 22:49:31.809000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 62 | 0.000 | 0.01 | 0.005 | - | - | /0.01 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 160+ | 62 | 0.057 | 0.12 | 0.089 | - | - | 0.09/0.13 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 80-99 | 62 | 0.151 | 0.37 | 0.261 | - | - | 0.31/0.37 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 60-79 | 62 | 0.006 | 0.13 | 0.068 | - | - | 0.08/0.11 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 140-159 | 62 | 0.134 | 0.09 | 0.112 | - | - | 0.09/0.13 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 120-139 | 62 | 0.293 | 0.16 | 0.226 | - | - | 0.16/0.17 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 100-119 | 62 | 0.358 | 0.25 | 0.304 | - | - | 0.21/0.24 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
