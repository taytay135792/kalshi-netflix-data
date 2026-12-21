# Truth Social weekly paper market-making - 10-minute version

_Updated 2026-12-21 14:47 UTC. Paper only: nothing is traded._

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
- Posts in the last 30 min: 1
- Feed delay (2-minute poller): 77 posts: median 1.8 min, 90th pct 2.9 min, max 11.5 min
- Feed delay (10-minute poller): 77 posts: median 6.3 min, 90th pct 10.4 min, max 18.3 min
- Posts known to the model: 12059 (latest 2026-12-21 09:30:45.801000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 29 | 0.005 | 0.01 | 0.008 | - | - | 0.01/0.02 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 160+ | 29 | 0.061 | 0.11 | 0.086 | - | - | 0.11/0.13 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 80-99 | 29 | 0.237 | 0.23 | 0.234 | - | - | 0.23/0.25 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 60-79 | 29 | 0.079 | 0.37 | 0.225 | - | - | 0.25/0.32 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 140-159 | 29 | 0.108 | 0.04 | 0.074 | - | - | 0.04/0.06 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 120-139 | 29 | 0.214 | 0.12 | 0.167 | - | - | 0.12/0.13 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 100-119 | 29 | 0.295 | 0.15 | 0.222 | - | - | 0.16/0.19 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
