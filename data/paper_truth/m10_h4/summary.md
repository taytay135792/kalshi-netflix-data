# Truth Social weekly paper market-making - 10-minute version, faster-adapting model (half-life 4 days)

_Updated 2026-12-24 12:06 UTC. Paper only: nothing is traded._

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
| KXTRUTHSOCIAL-26DEC26-B89 | -25 | 0.3069 |
| KXTRUTHSOCIAL-26DEC26-T160 | -10 | 0.0452 |

Open weeks marked to fair: $-0.15

## Health

- Feed: last good poll 0.0 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-21: feed 8, Kalshi 8; 2026-12-22: feed 32, Kalshi 32; 2026-12-23: feed 6, Kalshi 6)
- Posts in the last 30 min: 1
- Feed delay (2-minute poller): 122 posts: median 1.9 min, 90th pct 2.8 min, max 11.5 min
- Feed delay (10-minute poller): 122 posts: median 5.9 min, 90th pct 10.3 min, max 18.3 min
- Posts known to the model: 12104 (latest 2026-12-24 07:04:17.523000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 74 | 0.000 | - | 0.000 | - | - | /0.01 | 1 new post(s) in the last 30 min |
| 160+ | 74 | 0.020 | 0.07 | 0.045 | - | - | 0.06/0.07 | 1 new post(s) in the last 30 min |
| 80-99 | 74 | 0.264 | 0.35 | 0.307 | - | - | 0.33/0.35 | 1 new post(s) in the last 30 min |
| 60-79 | 74 | 0.003 | 0.02 | 0.012 | - | - | 0.01/0.02 | 1 new post(s) in the last 30 min |
| 140-159 | 74 | 0.066 | - | 0.066 | - | - | 0.08/0.09 | 1 new post(s) in the last 30 min |
| 120-139 | 74 | 0.215 | - | 0.215 | - | - | 0.18/0.19 | 1 new post(s) in the last 30 min |
| 100-119 | 74 | 0.432 | - | 0.432 | - | - | 0.34/0.35 | 1 new post(s) in the last 30 min |
