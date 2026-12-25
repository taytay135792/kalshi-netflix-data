# Truth Social weekly paper market-making - 10-minute version

_Updated 2026-12-25 11:09 UTC. Paper only: nothing is traded._

Rules: bid fair-7c / offer fair+7c on every range; fair = half model, half last trade; no quotes for 30 min after a post; reduce-only after 85% of the week; 5 per fill, 25 per range.

## Settled weeks

**1 weeks, 179 contracts, P&L $-21.08 (-11.8c per contract), round trips 79%**
Backtest expectation (43 weeks, 10-minute version): +4.9c per contract, about $9 a week, 67% of weeks profitable, ~57% round trips. Expect live results to come in lower.

| week | result | fills | contracts | round trips | P&L |
|---|---|---|---|---|---|
| KXTRUTHSOCIAL-26DEC19 | <60 | 45 | 179 | 0.787 | $-21.08 |

## Open positions (marked at current fair value)

| range | position | fair now |
|---|---|---|
| KXTRUTHSOCIAL-26DEC26-B109 | +5 | 0.3379 |
| KXTRUTHSOCIAL-26DEC26-B89 | -25 | 0.4975 |
| KXTRUTHSOCIAL-26DEC26-T160 | -10 | 0.0152 |

Open weeks marked to fair: $-5.24

## Health

- Feed: last good poll 0.0 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-22: feed 32, Kalshi 32; 2026-12-23: feed 6, Kalshi 6; 2026-12-24: feed 2, Kalshi 2)
- Posts in the last 30 min: 1
- Feed delay (2-minute poller): 124 posts: median 1.9 min, 90th pct 2.8 min, max 11.5 min
- Feed delay (10-minute poller): 124 posts: median 6.0 min, 90th pct 10.3 min, max 18.3 min
- Posts known to the model: 12106 (latest 2026-12-25 06:00:20.124000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 76 | 0.000 | - | 0.000 | - | - | /0.01 | 1 new post(s) in the last 30 min |
| 160+ | 76 | 0.010 | 0.02 | 0.015 | - | - | 0.02/0.03 | 1 new post(s) in the last 30 min |
| 80-99 | 76 | 0.465 | 0.53 | 0.497 | - | - | 0.52/0.54 | 1 new post(s) in the last 30 min |
| 60-79 | 76 | 0.016 | 0.02 | 0.018 | - | - | 0.01/0.02 | 1 new post(s) in the last 30 min |
| 140-159 | 76 | 0.032 | 0.04 | 0.036 | - | - | 0.04/0.05 | 1 new post(s) in the last 30 min |
| 120-139 | 76 | 0.121 | 0.1 | 0.110 | - | - | 0.09/0.1 | 1 new post(s) in the last 30 min |
| 100-119 | 76 | 0.356 | 0.32 | 0.338 | - | - | 0.32/0.34 | 1 new post(s) in the last 30 min |
