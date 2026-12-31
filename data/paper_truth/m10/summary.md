# Truth Social weekly paper market-making - 10-minute version

_Updated 2026-12-31 03:19 UTC. Paper only: nothing is traded._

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
| KXTRUTHSOCIAL-27JAN02-B109 | +6 | 0.1206 |
| KXTRUTHSOCIAL-27JAN02-B69 | -25 | 0.4557 |
| KXTRUTHSOCIAL-27JAN02-B89 | +23 | 0.2856 |
| KXTRUTHSOCIAL-27JAN02-T60 | -25 | 0.1247 |

Open weeks marked to fair: $3.81

## Health

- Feed: last good poll 0.1 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-27: feed 7, Kalshi 7; 2026-12-28: feed 19, Kalshi 19; 2026-12-29: feed 12, Kalshi 12)
- Posts in the last 30 min: 1
- Feed delay (2-minute poller): 176 posts: median 1.9 min, 90th pct 2.9 min, max 11.5 min
- Feed delay (10-minute poller): 176 posts: median 6.0 min, 90th pct 10.3 min, max 18.3 min
- Posts known to the model: 12158 (latest 2026-12-30 21:53:58.710000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 42 | 0.059 | 0.19 | 0.125 | - | - | 0.14/0.17 | 1 new post(s) in the last 30 min |
| 160+ | 42 | 0.001 | 0.02 | 0.011 | - | - | 0.02/0.03 | 1 new post(s) in the last 30 min |
| 80-99 | 42 | 0.361 | 0.21 | 0.286 | - | - | 0.21/0.24 | 1 new post(s) in the last 30 min |
| 60-79 | 42 | 0.411 | 0.5 | 0.456 | - | - | 0.48/0.49 | 1 new post(s) in the last 30 min |
| 140-159 | 42 | 0.005 | 0.02 | 0.013 | - | - | 0.01/0.03 | 1 new post(s) in the last 30 min |
| 120-139 | 42 | 0.030 | 0.04 | 0.035 | - | - | 0.03/0.05 | 1 new post(s) in the last 30 min |
| 100-119 | 42 | 0.131 | 0.11 | 0.121 | - | - | 0.1/0.11 | 1 new post(s) in the last 30 min |
