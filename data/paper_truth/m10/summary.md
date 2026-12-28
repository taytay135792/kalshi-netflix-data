# Truth Social weekly paper market-making - 10-minute version

_Updated 2026-12-28 21:53 UTC. Paper only: nothing is traded._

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
| KXTRUTHSOCIAL-27JAN02-B109 | +6 | 0.2111 |
| KXTRUTHSOCIAL-27JAN02-B69 | -25 | 0.2719 |
| KXTRUTHSOCIAL-27JAN02-B89 | +18 | 0.3044 |
| KXTRUTHSOCIAL-27JAN02-T60 | -25 | 0.0804 |

Open weeks marked to fair: $10.08

## Health

- Feed: last good poll 0.0 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-25: feed 10, Kalshi 10; 2026-12-26: feed 1, Kalshi 1; 2026-12-27: feed 7, Kalshi 7)
- Posts in the last 30 min: 1
- Feed delay (2-minute poller): 159 posts: median 1.8 min, 90th pct 2.9 min, max 11.5 min
- Feed delay (10-minute poller): 159 posts: median 6.0 min, 90th pct 10.4 min, max 18.3 min
- Posts known to the model: 12141 (latest 2026-12-28 16:48:44.030000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 25 | 0.031 | 0.13 | 0.080 | - | - | 0.13/0.14 | 1 new post(s) in the last 30 min |
| 160+ | 25 | 0.010 | 0.05 | 0.030 | - | - | 0.05/0.06 | 1 new post(s) in the last 30 min |
| 80-99 | 25 | 0.349 | 0.26 | 0.304 | - | - | 0.26/0.27 | 1 new post(s) in the last 30 min |
| 60-79 | 25 | 0.214 | 0.33 | 0.272 | - | - | 0.32/0.33 | 1 new post(s) in the last 30 min |
| 140-159 | 25 | 0.034 | 0.04 | 0.037 | - | - | 0.04/0.05 | 1 new post(s) in the last 30 min |
| 120-139 | 25 | 0.110 | 0.07 | 0.090 | - | - | 0.07/0.08 | 1 new post(s) in the last 30 min |
| 100-119 | 25 | 0.252 | 0.17 | 0.211 | - | - | 0.17/0.18 | 1 new post(s) in the last 30 min |
