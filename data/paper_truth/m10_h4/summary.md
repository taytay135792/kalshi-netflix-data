# Truth Social weekly paper market-making - 10-minute version, faster-adapting model (half-life 4 days)

_Updated 2026-12-13 22:11 UTC. Paper only: nothing is traded._

Rules: bid fair-7c / offer fair+7c on every range; fair = half model, half last trade; no quotes for 30 min after a post; reduce-only after 85% of the week; 5 per fill, 25 per range.

## Settled weeks

**0 weeks, 0 contracts, P&L $0.00**
Backtest expectation (43 weeks, 10-minute version): +4.9c per contract, about $9 a week, 67% of weeks profitable, ~57% round trips. Expect live results to come in lower.

| week | result | fills | contracts | round trips | P&L |
|---|---|---|---|---|---|

## Open positions (marked at current fair value)

None.

## Health

- Feed: last good poll 0.1 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-10: feed 11, Kalshi 11; 2026-12-11: feed 2, Kalshi 2; 2026-12-12: feed 13, Kalshi 13)
- Posts in the last 30 min: 0
- Feed delay (2-minute poller): no new posts seen yet
- Feed delay (10-minute poller): no new posts seen yet
- Posts known to the model: 11984 (latest 2026-12-13 14:43:35.024000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 4 | 0.221 | 0.23 | 0.225 | 0.15 | 0.30 | 0.18/0.25 |  |
| 160+ | 4 | 0.002 | 0.1 | 0.051 | - | 0.13 | 0.09/0.11 |  |
| 80-99 | 4 | 0.267 | 0.22 | 0.243 | 0.17 | 0.32 | 0.18/0.23 |  |
| 60-79 | 4 | 0.359 | 0.3 | 0.329 | 0.25 | 0.40 | 0.22/0.31 |  |
| 140-159 | 4 | 0.007 | 0.09 | 0.049 | - | 0.12 | 0.06/0.1 |  |
| 120-139 | 4 | 0.032 | 0.06 | 0.046 | - | 0.12 | 0.06/0.09 |  |
| 100-119 | 4 | 0.113 | 0.1 | 0.106 | 0.03 | 0.18 | 0.08/0.13 |  |
