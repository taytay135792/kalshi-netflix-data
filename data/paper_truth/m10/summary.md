# Truth Social weekly paper market-making - 10-minute version

_Updated 2026-12-31 18:20 UTC. Paper only: nothing is traded._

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
| KXTRUTHSOCIAL-27JAN02-B109 | +6 | 0.0677 |
| KXTRUTHSOCIAL-27JAN02-B69 | -25 | 0.5025 |
| KXTRUTHSOCIAL-27JAN02-B89 | +25 | 0.2151 |
| KXTRUTHSOCIAL-27JAN02-T60 | -25 | 0.1784 |

Open weeks marked to fair: $-0.68

## Health

- Feed: last good poll 0.0 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-28: feed 19, Kalshi 19; 2026-12-29: feed 12, Kalshi 12; 2026-12-30: feed 4, Kalshi 4)
- Posts in the last 30 min: 0
- Feed delay (2-minute poller): 177 posts: median 1.9 min, 90th pct 2.9 min, max 11.5 min
- Feed delay (10-minute poller): 177 posts: median 5.9 min, 90th pct 10.3 min, max 18.3 min
- Posts known to the model: 12159 (latest 2026-12-31 09:05:36.861000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 43 | 0.137 | 0.22 | 0.178 | 0.10 | - | 0.18/0.22 |  |
| 160+ | 43 | 0.000 | 0.03 | 0.015 | - | - | 0.01/0.03 | fair outside 3-97% |
| 80-99 | 43 | 0.270 | 0.16 | 0.215 | - | 0.29 | 0.14/0.17 |  |
| 60-79 | 43 | 0.515 | 0.49 | 0.502 | 0.43 | - | 0.51/0.57 |  |
| 140-159 | 43 | 0.001 | - | 0.001 | - | - | 0.01/0.03 | fair outside 3-97% |
| 120-139 | 43 | 0.011 | 0.02 | 0.015 | - | - | 0.01/0.03 | fair outside 3-97% |
| 100-119 | 43 | 0.065 | 0.07 | 0.068 | - | 0.14 | 0.08/0.09 |  |
