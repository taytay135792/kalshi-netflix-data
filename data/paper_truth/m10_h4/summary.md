# Truth Social weekly paper market-making - 10-minute version, faster-adapting model (half-life 4 days)

_Updated 2026-12-23 14:33 UTC. Paper only: nothing is traded._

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
- Count check vs Kalshi daily settlements: ok (2026-12-20: feed 27, Kalshi 27; 2026-12-21: feed 8, Kalshi 8; 2026-12-22: feed 32, Kalshi 32)
- Posts in the last 30 min: 1
- Feed delay (2-minute poller): 116 posts: median 1.9 min, 90th pct 2.9 min, max 11.5 min
- Feed delay (10-minute poller): 116 posts: median 6.0 min, 90th pct 10.3 min, max 18.3 min
- Posts known to the model: 12098 (latest 2026-12-23 09:24:40.995000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 68 | 0.000 | - | 0.000 | - | - | /0.01 | 1 new post(s) in the last 30 min |
| 160+ | 68 | 0.056 | - | 0.056 | - | - | 0.11/0.13 | 1 new post(s) in the last 30 min |
| 80-99 | 68 | 0.140 | 0.23 | 0.185 | - | - | 0.23/0.27 | 1 new post(s) in the last 30 min |
| 60-79 | 68 | 0.003 | 0.01 | 0.006 | - | - | 0.01/0.02 | 1 new post(s) in the last 30 min |
| 140-159 | 68 | 0.134 | 0.13 | 0.132 | - | - | 0.11/0.13 | 1 new post(s) in the last 30 min |
| 120-139 | 68 | 0.299 | 0.21 | 0.254 | - | - | 0.18/0.21 | 1 new post(s) in the last 30 min |
| 100-119 | 68 | 0.368 | 0.33 | 0.349 | - | - | 0.32/0.34 | 1 new post(s) in the last 30 min |
