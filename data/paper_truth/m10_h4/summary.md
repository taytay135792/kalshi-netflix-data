# Truth Social weekly paper market-making - 10-minute version, faster-adapting model (half-life 4 days)

_Updated 2026-12-20 20:46 UTC. Paper only: nothing is traded._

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
- Posts in the last 30 min: 0
- Feed delay (2-minute poller): 57 posts: median 1.9 min, 90th pct 2.9 min, max 11.5 min
- Feed delay (10-minute poller): 57 posts: median 5.5 min, 90th pct 10.3 min, max 17.3 min
- Posts known to the model: 12039 (latest 2026-12-20 14:51:51.202000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 9 | 0.344 | 0.17 | 0.257 | - | - | 0.13/0.18 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 160+ | 9 | 0.000 | 0.12 | 0.060 | - | - | 0.12/0.13 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 80-99 | 9 | 0.191 | 0.23 | 0.210 | - | - | 0.23/0.24 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 60-79 | 9 | 0.412 | 0.24 | 0.326 | - | - | 0.24/0.29 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 140-159 | 9 | 0.001 | 0.06 | 0.030 | - | - | 0.06/0.07 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 120-139 | 9 | 0.007 | 0.09 | 0.049 | - | - | 0.09/0.12 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 100-119 | 9 | 0.046 | 0.15 | 0.098 | - | - | 0.14/0.17 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
