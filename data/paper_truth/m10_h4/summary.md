# Truth Social weekly paper market-making - 10-minute version, faster-adapting model (half-life 4 days)

_Updated 2026-12-14 11:22 UTC. Paper only: nothing is traded._

Rules: bid fair-7c / offer fair+7c on every range; fair = half model, half last trade; no quotes for 30 min after a post; reduce-only after 85% of the week; 5 per fill, 25 per range.

## Settled weeks

**0 weeks, 0 contracts, P&L $0.00**
Backtest expectation (43 weeks, 10-minute version): +4.9c per contract, about $9 a week, 67% of weeks profitable, ~57% round trips. Expect live results to come in lower.

| week | result | fills | contracts | round trips | P&L |
|---|---|---|---|---|---|

## Open positions (marked at current fair value)

None.

## Health

- Feed: last good poll 0.0 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-11: feed 2, Kalshi 2; 2026-12-12: feed 13, Kalshi 13; 2026-12-13: feed 5, Kalshi 5)
- Posts in the last 30 min: 1
- Feed delay (2-minute poller): 2 posts: median 2.0 min, 90th pct 2.5 min, max 2.6 min
- Feed delay (10-minute poller): 2 posts: median 8.9 min, 90th pct 10.2 min, max 10.5 min
- Posts known to the model: 11986 (latest 2026-12-14 06:11:33.346000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 6 | 0.362 | - | 0.362 | - | - | 0.24/0.25 | 1 new post(s) in the last 30 min |
| 160+ | 6 | 0.001 | 0.08 | 0.040 | - | - | 0.07/0.08 | 1 new post(s) in the last 30 min |
| 80-99 | 6 | 0.193 | 0.25 | 0.221 | - | - | 0.23/0.25 | 1 new post(s) in the last 30 min |
| 60-79 | 6 | 0.365 | 0.24 | 0.302 | - | - | 0.23/0.25 | 1 new post(s) in the last 30 min |
| 140-159 | 6 | 0.003 | 0.07 | 0.036 | - | - | 0.06/0.07 | 1 new post(s) in the last 30 min |
| 120-139 | 6 | 0.015 | - | 0.015 | - | - | 0.08/0.09 | 1 new post(s) in the last 30 min |
| 100-119 | 6 | 0.062 | - | 0.062 | - | - | 0.12/0.13 | 1 new post(s) in the last 30 min |
