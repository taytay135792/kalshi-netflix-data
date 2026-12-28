# Truth Social weekly paper market-making - 10-minute version

_Updated 2026-12-28 02:11 UTC. Paper only: nothing is traded._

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
| KXTRUTHSOCIAL-27JAN02-B109 | +6 | 0.1479 |
| KXTRUTHSOCIAL-27JAN02-B89 | +11 | 0.2438 |
| KXTRUTHSOCIAL-27JAN02-T60 | -23 | 0.2264 |

Open weeks marked to fair: $2.85

## Health

- Feed: last good poll 0.0 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-24: feed 2, Kalshi 2; 2026-12-25: feed 10, Kalshi 10; 2026-12-26: feed 1, Kalshi 1)
- Posts in the last 30 min: 1
- Feed delay (2-minute poller): 141 posts: median 1.8 min, 90th pct 2.8 min, max 11.5 min
- Feed delay (10-minute poller): 141 posts: median 6.1 min, 90th pct 10.4 min, max 18.3 min
- Posts known to the model: 12123 (latest 2026-12-27 21:05:35.698000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 7 | 0.103 | 0.35 | 0.226 | - | - | 0.34/0.35 | 1 new post(s) in the last 30 min |
| 160+ | 7 | 0.009 | 0.05 | 0.030 | - | - | 0.05/0.06 | 1 new post(s) in the last 30 min |
| 80-99 | 7 | 0.308 | 0.18 | 0.244 | - | - | 0.18/0.19 | 1 new post(s) in the last 30 min |
| 60-79 | 7 | 0.272 | 0.28 | 0.276 | - | - | 0.28/0.29 | 1 new post(s) in the last 30 min |
| 140-159 | 7 | 0.028 | 0.04 | 0.034 | - | - | 0.04/0.05 | 1 new post(s) in the last 30 min |
| 120-139 | 7 | 0.085 | 0.05 | 0.067 | - | - | 0.05/0.06 | 1 new post(s) in the last 30 min |
| 100-119 | 7 | 0.196 | 0.1 | 0.148 | - | - | 0.1/0.11 | 1 new post(s) in the last 30 min |
