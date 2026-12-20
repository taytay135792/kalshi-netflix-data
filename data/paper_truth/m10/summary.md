# Truth Social weekly paper market-making - 10-minute version

_Updated 2026-12-20 22:25 UTC. Paper only: nothing is traded._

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
- Count check vs Kalshi daily settlements: feed count off on 2026-12-19 (feed 10, Kalshi 12) (2026-12-17: feed 11, Kalshi 11; 2026-12-18: feed 10, Kalshi 10; 2026-12-19: feed 10, Kalshi 12)
- Posts in the last 30 min: 1
- Feed delay (2-minute poller): 61 posts: median 1.9 min, 90th pct 2.8 min, max 11.5 min
- Feed delay (10-minute poller): 61 posts: median 6.3 min, 90th pct 10.3 min, max 17.3 min
- Posts known to the model: 12043 (latest 2026-12-20 16:58:39.834000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 13 | 0.029 | 0.15 | 0.089 | - | - | 0.13/0.14 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 160+ | 13 | 0.032 | 0.12 | 0.076 | - | - | 0.12/0.13 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 80-99 | 13 | 0.288 | 0.22 | 0.254 | - | - | 0.21/0.22 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 60-79 | 13 | 0.157 | 0.28 | 0.218 | - | - | 0.28/0.29 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 140-159 | 13 | 0.068 | 0.06 | 0.064 | - | - | 0.06/0.07 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 120-139 | 13 | 0.159 | 0.09 | 0.124 | - | - | 0.09/0.1 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 100-119 | 13 | 0.268 | 0.14 | 0.204 | - | - | 0.15/0.17 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
