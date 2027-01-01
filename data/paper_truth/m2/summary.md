# Truth Social weekly paper market-making - 2-minute version

_Updated 2027-01-01 20:50 UTC. Paper only: nothing is traded._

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
| KXTRUTHSOCIAL-27JAN02-B109 | +6 | 0.0434 |
| KXTRUTHSOCIAL-27JAN02-B69 | -17 | 0.6238 |
| KXTRUTHSOCIAL-27JAN02-B89 | +25 | 0.1487 |
| KXTRUTHSOCIAL-27JAN02-T60 | -25 | 0.1733 |

Open weeks marked to fair: $-7.79

## Health

- Feed: last good poll 0.1 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-29: feed 12, Kalshi 12; 2026-12-30: feed 4, Kalshi 4; 2026-12-31: feed 8, Kalshi 8)
- Posts in the last 30 min: 1
- Feed delay (2-minute poller): 186 posts: median 1.9 min, 90th pct 3.2 min, max 15.1 min
- Feed delay (10-minute poller): 186 posts: median 6.1 min, 90th pct 10.5 min, max 22.1 min
- Posts known to the model: 12169 (latest 2027-01-01 15:33:57.630000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 53 | 0.137 | 0.21 | 0.173 | - | - | 0.16/0.26 | 1 new post(s) in the last 30 min |
| 160+ | 53 | 0.000 | - | 0.000 | - | - | /0.02 | 1 new post(s) in the last 30 min |
| 80-99 | 53 | 0.158 | 0.14 | 0.149 | - | - | 0.14/0.16 | 1 new post(s) in the last 30 min |
| 60-79 | 53 | 0.688 | 0.56 | 0.624 | - | - | 0.58/0.64 | 1 new post(s) in the last 30 min |
| 140-159 | 53 | 0.000 | - | 0.000 | - | - | /0.01 | 1 new post(s) in the last 30 min |
| 120-139 | 53 | 0.001 | - | 0.001 | - | - | /0.02 | 1 new post(s) in the last 30 min |
| 100-119 | 53 | 0.017 | 0.07 | 0.043 | - | - | 0.04/0.07 | 1 new post(s) in the last 30 min |
