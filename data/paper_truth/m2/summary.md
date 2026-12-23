# Truth Social weekly paper market-making - 2-minute version

_Updated 2026-12-23 04:00 UTC. Paper only: nothing is traded._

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

- Feed: last good poll 0.2 min ago (ok)
- Count check vs Kalshi daily settlements: feed count off on 2026-12-19 (feed 10, Kalshi 12) (2026-12-19: feed 10, Kalshi 12; 2026-12-20: feed 27, Kalshi 27; 2026-12-21: feed 8, Kalshi 8)
- Posts in the last 30 min: 24
- Feed delay (2-minute poller): 112 posts: median 1.9 min, 90th pct 2.8 min, max 11.5 min
- Feed delay (10-minute poller): 110 posts: median 6.2 min, 90th pct 10.4 min, max 18.3 min
- Posts known to the model: 12094 (latest 2026-12-22 22:56:12.488000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 64 | 0.000 | 0.01 | 0.005 | - | - | /0.01 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 160+ | 64 | 0.065 | 0.13 | 0.098 | - | - | 0.11/0.17 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 80-99 | 64 | 0.127 | 0.23 | 0.179 | - | - | 0.23/0.26 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 60-79 | 64 | 0.004 | 0.04 | 0.022 | - | - | 0.03/0.04 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 140-159 | 64 | 0.148 | 0.12 | 0.134 | - | - | 0.11/0.14 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 120-139 | 64 | 0.308 | 0.19 | 0.249 | - | - | 0.18/0.2 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 100-119 | 64 | 0.349 | 0.25 | 0.299 | - | - | 0.23/0.24 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
