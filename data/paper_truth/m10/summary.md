# Truth Social weekly paper market-making - 10-minute version

_Updated 2026-12-25 18:49 UTC. Paper only: nothing is traded._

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
| KXTRUTHSOCIAL-26DEC26-B109 | +5 | 0.4255 |
| KXTRUTHSOCIAL-26DEC26-B89 | -25 | 0.4444 |
| KXTRUTHSOCIAL-26DEC26-T160 | -10 | 0.0063 |

Open weeks marked to fair: $-3.39

## Health

- Feed: last good poll 0.0 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-22: feed 32, Kalshi 32; 2026-12-23: feed 6, Kalshi 6; 2026-12-24: feed 2, Kalshi 2)
- Posts in the last 30 min: 3
- Feed delay (2-minute poller): 131 posts: median 1.9 min, 90th pct 2.8 min, max 11.5 min
- Feed delay (10-minute poller): 131 posts: median 6.1 min, 90th pct 10.4 min, max 18.3 min
- Posts known to the model: 12113 (latest 2026-12-25 13:29:26.121000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 83 | 0.000 | - | 0.000 | - | - | /0.01 | 3 new post(s) in the last 30 min |
| 160+ | 83 | 0.003 | 0.01 | 0.006 | - | - | /0.01 | 3 new post(s) in the last 30 min |
| 80-99 | 83 | 0.389 | 0.5 | 0.444 | - | - | 0.43/0.48 | 3 new post(s) in the last 30 min |
| 60-79 | 83 | 0.000 | 0.01 | 0.005 | - | - | /0.01 | 3 new post(s) in the last 30 min |
| 140-159 | 83 | 0.019 | 0.04 | 0.029 | - | - | 0.04/0.05 | 3 new post(s) in the last 30 min |
| 120-139 | 83 | 0.119 | 0.11 | 0.114 | - | - | 0.11/0.12 | 3 new post(s) in the last 30 min |
| 100-119 | 83 | 0.471 | 0.38 | 0.425 | - | - | 0.4/0.43 | 3 new post(s) in the last 30 min |
