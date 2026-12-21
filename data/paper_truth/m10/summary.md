# Truth Social weekly paper market-making - 10-minute version

_Updated 2026-12-21 03:56 UTC. Paper only: nothing is traded._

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
- Posts in the last 30 min: 0
- Feed delay (2-minute poller): 67 posts: median 1.9 min, 90th pct 3.0 min, max 11.5 min
- Feed delay (10-minute poller): 67 posts: median 6.3 min, 90th pct 10.4 min, max 18.3 min
- Posts known to the model: 12049 (latest 2026-12-20 21:52:32.997000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 19 | 0.019 | 0.1 | 0.060 | - | - | 0.09/0.1 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 160+ | 19 | 0.035 | 0.14 | 0.087 | - | - | 0.14/0.15 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 80-99 | 19 | 0.284 | 0.25 | 0.267 | - | - | 0.22/0.25 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 60-79 | 19 | 0.138 | 0.28 | 0.209 | - | - | 0.26/0.27 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 140-159 | 19 | 0.074 | 0.06 | 0.067 | - | - | 0.06/0.07 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 120-139 | 19 | 0.170 | 0.09 | 0.130 | - | - | 0.09/0.1 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 100-119 | 19 | 0.279 | 0.16 | 0.220 | - | - | 0.15/0.17 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
