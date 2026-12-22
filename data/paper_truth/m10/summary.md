# Truth Social weekly paper market-making - 10-minute version

_Updated 2026-12-22 05:08 UTC. Paper only: nothing is traded._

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
- Count check vs Kalshi daily settlements: feed count off on 2026-12-19 (feed 10, Kalshi 12) (2026-12-18: feed 10, Kalshi 10; 2026-12-19: feed 10, Kalshi 12; 2026-12-20: feed 27, Kalshi 27)
- Posts in the last 30 min: 0
- Feed delay (2-minute poller): 83 posts: median 1.8 min, 90th pct 2.9 min, max 11.5 min
- Feed delay (10-minute poller): 83 posts: median 6.7 min, 90th pct 10.4 min, max 18.3 min
- Posts known to the model: 12065 (latest 2026-12-21 17:28:05.300000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 35 | 0.008 | 0.04 | 0.024 | - | - | 0.02/0.04 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 160+ | 35 | 0.044 | 0.1 | 0.072 | - | - | 0.09/0.11 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 80-99 | 35 | 0.286 | 0.28 | 0.283 | - | - | 0.28/0.3 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 60-79 | 35 | 0.118 | 0.26 | 0.189 | - | - | 0.24/0.25 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 140-159 | 35 | 0.080 | 0.06 | 0.070 | - | - | 0.06/0.07 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 120-139 | 35 | 0.176 | 0.12 | 0.148 | - | - | 0.12/0.13 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 100-119 | 35 | 0.287 | 0.21 | 0.249 | - | - | 0.21/0.22 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
