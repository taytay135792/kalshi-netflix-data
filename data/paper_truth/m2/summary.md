# Truth Social weekly paper market-making - 2-minute version

_Updated 2026-12-23 03:30 UTC. Paper only: nothing is traded._

Rules: bid fair-7c / offer fair+7c on every range; fair = half model, half last trade; no quotes for 30 min after a post; reduce-only after 85% of the week; 5 per fill, 25 per range.

## Settled weeks

**1 weeks, 134 contracts, P&L $-19.25 (-14.4c per contract), round trips 70%**
Backtest expectation (43 weeks, 10-minute version): +4.9c per contract, about $9 a week, 67% of weeks profitable, ~57% round trips. Expect live results to come in lower.

| week | result | fills | contracts | round trips | P&L |
|---|---|---|---|---|---|
| KXTRUTHSOCIAL-26DEC19 | <60 | 32 | 134 | 0.699 | $-19.25 |

## Open positions (marked at current fair value)

None.

## Health

- Feed: last good poll 0.1 min ago (ok)
- Count check vs Kalshi daily settlements: feed count off on 2026-12-19 (feed 10, Kalshi 12) (2026-12-19: feed 10, Kalshi 12; 2026-12-20: feed 27, Kalshi 27; 2026-12-21: feed 8, Kalshi 8)
- Posts in the last 30 min: 1
- Feed delay (2-minute poller): 88 posts: median 1.8 min, 90th pct 2.8 min, max 11.5 min
- Feed delay (10-minute poller): 87 posts: median 6.7 min, 90th pct 10.4 min, max 18.3 min
- Posts known to the model: 12070 (latest 2026-12-22 22:26:14.302000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 40 | 0.010 | 0.07 | 0.040 | - | - | 0.04/0.06 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 160+ | 40 | 0.012 | 0.05 | 0.031 | - | - | 0.04/0.05 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 80-99 | 40 | 0.364 | 0.29 | 0.327 | - | - | 0.29/0.33 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 60-79 | 40 | 0.178 | 0.32 | 0.249 | - | - | 0.32/0.35 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 140-159 | 40 | 0.038 | 0.05 | 0.044 | - | - | 0.02/0.03 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 120-139 | 40 | 0.121 | 0.07 | 0.096 | - | - | 0.07/0.08 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 100-119 | 40 | 0.276 | 0.19 | 0.233 | - | - | 0.17/0.18 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
