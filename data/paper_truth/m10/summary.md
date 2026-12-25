# Truth Social weekly paper market-making - 10-minute version

_Updated 2026-12-25 14:09 UTC. Paper only: nothing is traded._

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
| KXTRUTHSOCIAL-26DEC26-B109 | +5 | 0.3396 |
| KXTRUTHSOCIAL-26DEC26-B89 | -25 | 0.5293 |
| KXTRUTHSOCIAL-26DEC26-T160 | -10 | 0.012 |

Open weeks marked to fair: $-5.99

## Health

- Feed: last good poll 0.0 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-22: feed 32, Kalshi 32; 2026-12-23: feed 6, Kalshi 6; 2026-12-24: feed 2, Kalshi 2)
- Posts in the last 30 min: 1
- Feed delay (2-minute poller): 125 posts: median 1.9 min, 90th pct 2.8 min, max 11.5 min
- Feed delay (10-minute poller): 125 posts: median 6.1 min, 90th pct 10.3 min, max 18.3 min
- Posts known to the model: 12107 (latest 2026-12-25 09:01:24.229000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 77 | 0.000 | - | 0.000 | - | - | /0.01 | 1 new post(s) in the last 30 min |
| 160+ | 77 | 0.004 | 0.02 | 0.012 | - | - | 0.02/0.03 | 1 new post(s) in the last 30 min |
| 80-99 | 77 | 0.509 | 0.55 | 0.529 | - | - | 0.54/0.55 | 1 new post(s) in the last 30 min |
| 60-79 | 77 | 0.011 | 0.02 | 0.015 | - | - | 0.01/0.02 | 1 new post(s) in the last 30 min |
| 140-159 | 77 | 0.020 | 0.04 | 0.030 | - | - | 0.04/0.05 | 1 new post(s) in the last 30 min |
| 120-139 | 77 | 0.098 | 0.09 | 0.094 | - | - | 0.09/0.1 | 1 new post(s) in the last 30 min |
| 100-119 | 77 | 0.359 | 0.32 | 0.340 | - | - | 0.32/0.34 | 1 new post(s) in the last 30 min |
