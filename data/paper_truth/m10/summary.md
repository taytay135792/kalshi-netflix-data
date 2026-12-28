# Truth Social weekly paper market-making - 10-minute version

_Updated 2026-12-28 16:13 UTC. Paper only: nothing is traded._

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
| KXTRUTHSOCIAL-27JAN02-B109 | +6 | 0.2176 |
| KXTRUTHSOCIAL-27JAN02-B69 | -12 | 0.2377 |
| KXTRUTHSOCIAL-27JAN02-B89 | +18 | 0.2784 |
| KXTRUTHSOCIAL-27JAN02-T60 | -25 | 0.0786 |

Open weeks marked to fair: $9.42

## Health

- Feed: last good poll 0.0 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-25: feed 10, Kalshi 10; 2026-12-26: feed 1, Kalshi 1; 2026-12-27: feed 7, Kalshi 7)
- Posts in the last 30 min: 1
- Feed delay (2-minute poller): 157 posts: median 1.8 min, 90th pct 2.9 min, max 11.5 min
- Feed delay (10-minute poller): 157 posts: median 6.0 min, 90th pct 10.4 min, max 18.3 min
- Posts known to the model: 12139 (latest 2026-12-28 11:00:20.098000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 23 | 0.027 | 0.13 | 0.079 | - | - | 0.08/0.13 | 1 new post(s) in the last 30 min |
| 160+ | 23 | 0.017 | 0.08 | 0.048 | - | - | 0.06/0.07 | 1 new post(s) in the last 30 min |
| 80-99 | 23 | 0.327 | 0.23 | 0.278 | - | - | 0.23/0.24 | 1 new post(s) in the last 30 min |
| 60-79 | 23 | 0.185 | 0.29 | 0.238 | - | - | 0.28/0.31 | 1 new post(s) in the last 30 min |
| 140-159 | 23 | 0.047 | 0.04 | 0.043 | - | - | 0.04/0.05 | 1 new post(s) in the last 30 min |
| 120-139 | 23 | 0.132 | 0.08 | 0.106 | - | - | 0.08/0.09 | 1 new post(s) in the last 30 min |
| 100-119 | 23 | 0.265 | 0.17 | 0.218 | - | - | 0.17/0.19 | 1 new post(s) in the last 30 min |
