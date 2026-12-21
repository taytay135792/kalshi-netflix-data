# Truth Social weekly paper market-making - 10-minute version, faster-adapting model (half-life 4 days)

_Updated 2026-12-21 14:37 UTC. Paper only: nothing is traded._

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
- Posts in the last 30 min: 1
- Feed delay (2-minute poller): 77 posts: median 1.8 min, 90th pct 2.9 min, max 11.5 min
- Feed delay (10-minute poller): 77 posts: median 6.3 min, 90th pct 10.4 min, max 18.3 min
- Posts known to the model: 12059 (latest 2026-12-21 09:30:45.801000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 29 | 0.021 | 0.01 | 0.015 | - | - | 0.01/0.02 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 160+ | 29 | 0.009 | 0.11 | 0.060 | - | - | 0.11/0.13 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 80-99 | 29 | 0.359 | 0.23 | 0.295 | - | - | 0.22/0.23 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 60-79 | 29 | 0.198 | 0.36 | 0.279 | - | - | 0.36/0.39 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 140-159 | 29 | 0.034 | 0.04 | 0.037 | - | - | 0.04/0.06 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 120-139 | 29 | 0.113 | 0.12 | 0.117 | - | - | 0.11/0.13 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 100-119 | 29 | 0.266 | 0.15 | 0.208 | - | - | 0.16/0.18 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
