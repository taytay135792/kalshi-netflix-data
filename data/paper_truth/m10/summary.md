# Truth Social weekly paper market-making - 10-minute version

_Updated 2026-12-23 22:54 UTC. Paper only: nothing is traded._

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
| KXTRUTHSOCIAL-26DEC26-B89 | -25 | 0.2415 |

Open weeks marked to fair: $0.11

## Health

- Feed: last good poll 0.0 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-20: feed 27, Kalshi 27; 2026-12-21: feed 8, Kalshi 8; 2026-12-22: feed 32, Kalshi 32)
- Posts in the last 30 min: 1
- Feed delay (2-minute poller): 117 posts: median 1.9 min, 90th pct 2.9 min, max 11.5 min
- Feed delay (10-minute poller): 117 posts: median 6.1 min, 90th pct 10.3 min, max 18.3 min
- Posts known to the model: 12099 (latest 2026-12-23 17:27:07.066000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 69 | 0.000 | 0.01 | 0.005 | - | - | /0.01 | 1 new post(s) in the last 30 min |
| 160+ | 69 | 0.041 | 0.1 | 0.071 | - | - | 0.07/0.08 | 1 new post(s) in the last 30 min |
| 80-99 | 69 | 0.163 | 0.32 | 0.241 | - | - | 0.31/0.34 | 1 new post(s) in the last 30 min |
| 60-79 | 69 | 0.003 | 0.02 | 0.011 | - | - | 0.01/0.02 | 1 new post(s) in the last 30 min |
| 140-159 | 69 | 0.114 | 0.1 | 0.107 | - | - | 0.09/0.1 | 1 new post(s) in the last 30 min |
| 120-139 | 69 | 0.285 | 0.19 | 0.237 | - | - | 0.18/0.2 | 1 new post(s) in the last 30 min |
| 100-119 | 69 | 0.395 | 0.32 | 0.357 | - | - | 0.32/0.33 | 1 new post(s) in the last 30 min |
