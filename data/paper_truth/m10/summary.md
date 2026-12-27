# Truth Social weekly paper market-making - 10-minute version

_Updated 2026-12-27 17:11 UTC. Paper only: nothing is traded._

Rules: bid fair-7c / offer fair+7c on every range; fair = half model, half last trade; no quotes for 30 min after a post; reduce-only after 85% of the week; 5 per fill, 25 per range.

## Settled weeks

**2 weeks, 219 contracts, P&L $-40.42 (-18.5c per contract), round trips 64%**
Backtest expectation (43 weeks, 10-minute version): +4.9c per contract, about $9 a week, 67% of weeks profitable, ~57% round trips. Expect live results to come in lower.

| week | result | fills | contracts | round trips | P&L |
|---|---|---|---|---|---|
| KXTRUTHSOCIAL-26DEC26 | 80-99 | 8 | 40 | 0.0 | $-19.34 |
| KXTRUTHSOCIAL-26DEC19 | <60 | 45 | 179 | 0.787 | $-21.08 |

## Open positions (marked at current fair value)

| range | position | fair now |
|---|---|---|
| KXTRUTHSOCIAL-27JAN02-B109 | +6 | 0.1431 |
| KXTRUTHSOCIAL-27JAN02-B89 | +11 | 0.2427 |
| KXTRUTHSOCIAL-27JAN02-T60 | -3 | 0.2263 |

Open weeks marked to fair: $0.93

## Health

- Feed: last good poll 0.0 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-24: feed 2, Kalshi 2; 2026-12-25: feed 10, Kalshi 10; 2026-12-26: feed 1, Kalshi 1)
- Posts in the last 30 min: 1
- Feed delay (2-minute poller): 135 posts: median 1.8 min, 90th pct 2.8 min, max 11.5 min
- Feed delay (10-minute poller): 135 posts: median 6.1 min, 90th pct 10.4 min, max 18.3 min
- Posts known to the model: 12117 (latest 2026-12-27 12:02:25.245000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 1 | 0.113 | 0.34 | 0.226 | - | - | 0.32/0.34 | 1 new post(s) in the last 30 min |
| 160+ | 1 | 0.012 | 0.05 | 0.031 | - | - | 0.05/0.06 | 1 new post(s) in the last 30 min |
| 80-99 | 1 | 0.295 | 0.19 | 0.243 | - | - | 0.18/0.2 | 1 new post(s) in the last 30 min |
| 60-79 | 1 | 0.262 | 0.29 | 0.276 | - | - | 0.29/0.31 | 1 new post(s) in the last 30 min |
| 140-159 | 1 | 0.032 | 0.05 | 0.041 | - | - | 0.05/0.06 | 1 new post(s) in the last 30 min |
| 120-139 | 1 | 0.090 | 0.06 | 0.075 | - | - | 0.05/0.07 | 1 new post(s) in the last 30 min |
| 100-119 | 1 | 0.196 | 0.09 | 0.143 | - | - | 0.09/0.12 | 1 new post(s) in the last 30 min |
