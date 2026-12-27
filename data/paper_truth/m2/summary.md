# Truth Social weekly paper market-making - 2-minute version

_Updated 2026-12-27 19:59 UTC. Paper only: nothing is traded._

Rules: bid fair-7c / offer fair+7c on every range; fair = half model, half last trade; no quotes for 30 min after a post; reduce-only after 85% of the week; 5 per fill, 25 per range.

## Settled weeks

**2 weeks, 169 contracts, P&L $-36.82 (-21.8c per contract), round trips 55%**
Backtest expectation (43 weeks, 10-minute version): +4.9c per contract, about $9 a week, 67% of weeks profitable, ~57% round trips. Expect live results to come in lower.

| week | result | fills | contracts | round trips | P&L |
|---|---|---|---|---|---|
| KXTRUTHSOCIAL-26DEC26 | 80-99 | 7 | 35 | 0.0 | $-17.57 |
| KXTRUTHSOCIAL-26DEC19 | <60 | 32 | 134 | 0.699 | $-19.25 |

## Open positions (marked at current fair value)

| range | position | fair now |
|---|---|---|
| KXTRUTHSOCIAL-27JAN02-B109 | +6 | 0.1529 |
| KXTRUTHSOCIAL-27JAN02-B89 | +1 | 0.2571 |
| KXTRUTHSOCIAL-27JAN02-T60 | -8 | 0.2128 |

Open weeks marked to fair: $1.27

## Health

- Feed: last good poll 0.2 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-24: feed 2, Kalshi 2; 2026-12-25: feed 10, Kalshi 10; 2026-12-26: feed 1, Kalshi 1)
- Posts in the last 30 min: 2
- Feed delay (2-minute poller): 138 posts: median 1.8 min, 90th pct 2.8 min, max 11.5 min
- Feed delay (10-minute poller): 138 posts: median 6.1 min, 90th pct 10.4 min, max 18.3 min
- Posts known to the model: 12120 (latest 2026-12-27 14:47:55.487000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 4 | 0.096 | 0.33 | 0.213 | - | - | 0.32/0.33 | 2 new post(s) in the last 30 min |
| 160+ | 4 | 0.012 | 0.05 | 0.031 | - | - | 0.05/0.06 | 2 new post(s) in the last 30 min |
| 80-99 | 4 | 0.304 | 0.21 | 0.257 | - | - | 0.19/0.21 | 2 new post(s) in the last 30 min |
| 60-79 | 4 | 0.256 | 0.3 | 0.278 | - | - | 0.28/0.31 | 2 new post(s) in the last 30 min |
| 140-159 | 4 | 0.033 | 0.04 | 0.036 | - | - | 0.04/0.05 | 2 new post(s) in the last 30 min |
| 120-139 | 4 | 0.094 | 0.05 | 0.072 | - | - | 0.05/0.07 | 2 new post(s) in the last 30 min |
| 100-119 | 4 | 0.206 | 0.1 | 0.153 | - | - | 0.09/0.11 | 2 new post(s) in the last 30 min |
