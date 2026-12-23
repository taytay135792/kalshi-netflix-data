# Truth Social weekly paper market-making - 10-minute version, faster-adapting model (half-life 4 days)

_Updated 2026-12-23 23:54 UTC. Paper only: nothing is traded._

Rules: bid fair-7c / offer fair+7c on every range; fair = half model, half last trade; no quotes for 30 min after a post; reduce-only after 85% of the week; 5 per fill, 25 per range.

## Settled weeks

**1 weeks, 115 contracts, P&L $29.50 (25.7c per contract), round trips 35%**
Backtest expectation (43 weeks, 10-minute version): +4.9c per contract, about $9 a week, 67% of weeks profitable, ~57% round trips. Expect live results to come in lower.

| week | result | fills | contracts | round trips | P&L |
|---|---|---|---|---|---|
| KXTRUTHSOCIAL-26DEC19 | <60 | 28 | 115 | 0.348 | $29.50 |

## Open positions (marked at current fair value)

| range | position | fair now |
|---|---|---|
| KXTRUTHSOCIAL-26DEC26-B89 | -25 | 0.2094 |

Open weeks marked to fair: $1.56

## Health

- Feed: last good poll 0.1 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-20: feed 27, Kalshi 27; 2026-12-21: feed 8, Kalshi 8; 2026-12-22: feed 32, Kalshi 32)
- Posts in the last 30 min: 3
- Feed delay (2-minute poller): 120 posts: median 1.8 min, 90th pct 2.9 min, max 11.5 min
- Feed delay (10-minute poller): 120 posts: median 6.0 min, 90th pct 10.3 min, max 18.3 min
- Posts known to the model: 12102 (latest 2026-12-23 18:48:48.723000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 72 | 0.000 | - | 0.000 | - | - | /0.01 | 3 new post(s) in the last 30 min |
| 160+ | 72 | 0.032 | 0.08 | 0.056 | - | - | 0.07/0.08 | 3 new post(s) in the last 30 min |
| 80-99 | 72 | 0.159 | 0.26 | 0.209 | - | - | 0.26/0.3 | 3 new post(s) in the last 30 min |
| 60-79 | 72 | 0.001 | 0.01 | 0.006 | - | - | 0.01/0.02 | 3 new post(s) in the last 30 min |
| 140-159 | 72 | 0.103 | 0.09 | 0.096 | - | - | 0.08/0.09 | 3 new post(s) in the last 30 min |
| 120-139 | 72 | 0.285 | 0.19 | 0.238 | - | - | 0.18/0.21 | 3 new post(s) in the last 30 min |
| 100-119 | 72 | 0.419 | 0.35 | 0.385 | - | - | 0.34/0.36 | 3 new post(s) in the last 30 min |
