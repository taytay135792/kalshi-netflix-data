# Truth Social weekly paper market-making - 10-minute version

_Updated 2027-01-01 18:52 UTC. Paper only: nothing is traded._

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
| KXTRUTHSOCIAL-27JAN02-B109 | +6 | 0.0464 |
| KXTRUTHSOCIAL-27JAN02-B69 | -17 | 0.6065 |
| KXTRUTHSOCIAL-27JAN02-B89 | +25 | 0.1687 |
| KXTRUTHSOCIAL-27JAN02-T60 | -25 | 0.1443 |

Open weeks marked to fair: $-2.85

## Health

- Feed: last good poll 0.0 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-29: feed 12, Kalshi 12; 2026-12-30: feed 4, Kalshi 4; 2026-12-31: feed 8, Kalshi 8)
- Posts in the last 30 min: 1
- Feed delay (2-minute poller): 186 posts: median 1.9 min, 90th pct 3.2 min, max 15.1 min
- Feed delay (10-minute poller): 186 posts: median 6.1 min, 90th pct 10.5 min, max 22.1 min
- Posts known to the model: 12168 (latest 2027-01-01 13:32:40.791000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 52 | 0.144 | - | 0.144 | - | - | 0.19/0.26 | 1 new post(s) in the last 30 min |
| 160+ | 52 | 0.000 | - | 0.000 | - | - | /0.02 | 1 new post(s) in the last 30 min |
| 80-99 | 52 | 0.177 | 0.16 | 0.169 | - | - | 0.14/0.17 | 1 new post(s) in the last 30 min |
| 60-79 | 52 | 0.653 | 0.56 | 0.607 | - | - | 0.55/0.61 | 1 new post(s) in the last 30 min |
| 140-159 | 52 | 0.000 | - | 0.000 | - | - | /0.01 | 1 new post(s) in the last 30 min |
| 120-139 | 52 | 0.002 | 0.01 | 0.006 | - | - | /0.02 | 1 new post(s) in the last 30 min |
| 100-119 | 52 | 0.023 | 0.07 | 0.046 | - | - | 0.04/0.07 | 1 new post(s) in the last 30 min |
