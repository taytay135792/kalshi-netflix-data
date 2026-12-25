# Truth Social weekly paper market-making - 10-minute version, faster-adapting model (half-life 4 days)

_Updated 2026-12-25 17:30 UTC. Paper only: nothing is traded._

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
| KXTRUTHSOCIAL-26DEC26-B109 | +5 | 0.3522 |
| KXTRUTHSOCIAL-26DEC26-B89 | -25 | 0.5669 |
| KXTRUTHSOCIAL-26DEC26-T160 | -10 | 0.0052 |

Open weeks marked to fair: $-6.26

## Health

- Feed: last good poll 0.1 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-22: feed 32, Kalshi 32; 2026-12-23: feed 6, Kalshi 6; 2026-12-24: feed 2, Kalshi 2)
- Posts in the last 30 min: 2
- Feed delay (2-minute poller): 128 posts: median 1.9 min, 90th pct 2.8 min, max 11.5 min
- Feed delay (10-minute poller): 128 posts: median 6.0 min, 90th pct 10.4 min, max 18.3 min
- Posts known to the model: 12110 (latest 2026-12-25 12:09:27.779000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 80 | 0.000 | - | 0.000 | - | - | /0.01 | 2 new post(s) in the last 30 min |
| 160+ | 80 | 0.000 | 0.01 | 0.005 | - | - | 0.01/0.02 | 2 new post(s) in the last 30 min |
| 80-99 | 80 | 0.614 | 0.52 | 0.567 | - | - | 0.5/0.52 | 2 new post(s) in the last 30 min |
| 60-79 | 80 | 0.000 | 0.01 | 0.005 | - | - | /0.01 | 2 new post(s) in the last 30 min |
| 140-159 | 80 | 0.004 | 0.04 | 0.022 | - | - | 0.04/0.05 | 2 new post(s) in the last 30 min |
| 120-139 | 80 | 0.047 | 0.09 | 0.069 | - | - | 0.09/0.1 | 2 new post(s) in the last 30 min |
| 100-119 | 80 | 0.334 | 0.37 | 0.352 | - | - | 0.36/0.39 | 2 new post(s) in the last 30 min |
