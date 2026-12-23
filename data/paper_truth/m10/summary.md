# Truth Social weekly paper market-making - 10-minute version

_Updated 2026-12-23 04:11 UTC. Paper only: nothing is traded._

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
- Posts in the last 30 min: 14
- Feed delay (2-minute poller): 115 posts: median 1.9 min, 90th pct 2.9 min, max 11.5 min
- Feed delay (10-minute poller): 115 posts: median 6.0 min, 90th pct 10.3 min, max 18.3 min
- Posts known to the model: 12097 (latest 2026-12-22 23:00:05.899000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 67 | 0.000 | 0.01 | 0.005 | - | - | /0.01 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 160+ | 67 | 0.078 | 0.12 | 0.099 | - | - | 0.11/0.14 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 80-99 | 67 | 0.094 | 0.19 | 0.142 | - | - | 0.19/0.23 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 60-79 | 67 | 0.001 | 0.02 | 0.011 | - | - | 0.01/0.02 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 140-159 | 67 | 0.169 | 0.12 | 0.144 | - | - | 0.12/0.14 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 120-139 | 67 | 0.328 | 0.21 | 0.269 | - | - | 0.18/0.22 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
| 100-119 | 67 | 0.330 | 0.26 | 0.295 | - | - | 0.24/0.26 | feed count off on 2026-12-19 (feed 10, Kalshi 12) |
