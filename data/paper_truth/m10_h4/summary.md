# Truth Social weekly paper market-making - 10-minute version, faster-adapting model (half-life 4 days)

_Updated 2026-12-21 06:26 UTC. Paper only: nothing is traded._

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
- Feed delay (2-minute poller): 76 posts: median 1.9 min, 90th pct 2.9 min, max 11.5 min
- Feed delay (10-minute poller): 76 posts: median 6.4 min, 90th pct 10.4 min, max 18.3 min
- Posts known to the model: 12058 (latest 2026-12-21 00:12:14.173000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 28 | 0.020 | 0.07 | 0.045 | - | - | 0.05/0.07 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 160+ | 28 | 0.016 | 0.15 | 0.083 | - | - | 0.14/0.15 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 80-99 | 28 | 0.338 | 0.23 | 0.284 | - | - | 0.23/0.27 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 60-79 | 28 | 0.181 | 0.15 | 0.165 | - | - | 0.16/0.19 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 140-159 | 28 | 0.045 | 0.09 | 0.067 | - | - | 0.09/0.1 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 120-139 | 28 | 0.129 | 0.14 | 0.135 | - | - | 0.13/0.14 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 100-119 | 28 | 0.270 | 0.19 | 0.230 | - | - | 0.17/0.22 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
