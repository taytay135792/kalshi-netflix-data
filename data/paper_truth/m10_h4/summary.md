# Truth Social weekly paper market-making - 10-minute version, faster-adapting model (half-life 4 days)

_Updated 2026-12-25 00:18 UTC. Paper only: nothing is traded._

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
| KXTRUTHSOCIAL-26DEC26-B109 | +5 | 0.3806 |
| KXTRUTHSOCIAL-26DEC26-B89 | -25 | 0.4364 |
| KXTRUTHSOCIAL-26DEC26-T160 | -10 | 0.0163 |

Open weeks marked to fair: $-2.97

## Health

- Feed: last good poll 0.1 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-21: feed 8, Kalshi 8; 2026-12-22: feed 32, Kalshi 32; 2026-12-23: feed 6, Kalshi 6)
- Posts in the last 30 min: 1
- Feed delay (2-minute poller): 123 posts: median 1.9 min, 90th pct 2.8 min, max 11.5 min
- Feed delay (10-minute poller): 123 posts: median 6.0 min, 90th pct 10.4 min, max 18.3 min
- Posts known to the model: 12105 (latest 2026-12-24 19:07:33.191000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 75 | 0.000 | 0.01 | 0.005 | - | - | /0.01 | 1 new post(s) in the last 30 min |
| 160+ | 75 | 0.003 | 0.03 | 0.016 | - | - | 0.03/0.05 | 1 new post(s) in the last 30 min |
| 80-99 | 75 | 0.453 | 0.42 | 0.436 | - | - | 0.42/0.45 | 1 new post(s) in the last 30 min |
| 60-79 | 75 | 0.007 | 0.01 | 0.009 | - | - | 0.01/0.02 | 1 new post(s) in the last 30 min |
| 140-159 | 75 | 0.018 | 0.06 | 0.039 | - | - | 0.05/0.06 | 1 new post(s) in the last 30 min |
| 120-139 | 75 | 0.108 | - | 0.108 | - | - | 0.15/0.16 | 1 new post(s) in the last 30 min |
| 100-119 | 75 | 0.411 | 0.35 | 0.381 | - | - | 0.34/0.35 | 1 new post(s) in the last 30 min |
