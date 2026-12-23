# Truth Social weekly paper market-making - 10-minute version, faster-adapting model (half-life 4 days)

_Updated 2026-12-23 23:44 UTC. Paper only: nothing is traded._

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
| KXTRUTHSOCIAL-26DEC26-B89 | -25 | 0.2416 |

Open weeks marked to fair: $0.75

## Health

- Feed: last good poll 0.1 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-20: feed 27, Kalshi 27; 2026-12-21: feed 8, Kalshi 8; 2026-12-22: feed 32, Kalshi 32)
- Posts in the last 30 min: 2
- Feed delay (2-minute poller): 119 posts: median 1.8 min, 90th pct 2.9 min, max 11.5 min
- Feed delay (10-minute poller): 119 posts: median 6.1 min, 90th pct 10.3 min, max 18.3 min
- Posts known to the model: 12101 (latest 2026-12-23 18:35:59.329000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 71 | 0.000 | - | 0.000 | - | - | /0.01 | 2 new post(s) in the last 30 min |
| 160+ | 71 | 0.030 | 0.08 | 0.055 | - | - | 0.07/0.08 | 2 new post(s) in the last 30 min |
| 80-99 | 71 | 0.173 | 0.31 | 0.242 | - | - | 0.29/0.31 | 2 new post(s) in the last 30 min |
| 60-79 | 71 | 0.002 | 0.01 | 0.006 | - | - | 0.01/0.02 | 2 new post(s) in the last 30 min |
| 140-159 | 71 | 0.098 | 0.09 | 0.094 | - | - | 0.08/0.09 | 2 new post(s) in the last 30 min |
| 120-139 | 71 | 0.276 | 0.19 | 0.233 | - | - | 0.18/0.2 | 2 new post(s) in the last 30 min |
| 100-119 | 71 | 0.420 | 0.33 | 0.375 | - | - | 0.35/0.36 | 2 new post(s) in the last 30 min |
