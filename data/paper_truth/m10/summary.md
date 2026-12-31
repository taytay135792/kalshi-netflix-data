# Truth Social weekly paper market-making - 10-minute version

_Updated 2026-12-31 19:10 UTC. Paper only: nothing is traded._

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
| KXTRUTHSOCIAL-27JAN02-B109 | +6 | 0.0775 |
| KXTRUTHSOCIAL-27JAN02-B69 | -25 | 0.5014 |
| KXTRUTHSOCIAL-27JAN02-B89 | +25 | 0.2349 |
| KXTRUTHSOCIAL-27JAN02-T60 | -25 | 0.129 |

Open weeks marked to fair: $1.13

## Health

- Feed: last good poll 0.0 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-28: feed 19, Kalshi 19; 2026-12-29: feed 12, Kalshi 12; 2026-12-30: feed 4, Kalshi 4)
- Posts in the last 30 min: 0
- Feed delay (2-minute poller): 179 posts: median 1.9 min, 90th pct 3.0 min, max 14.2 min
- Feed delay (10-minute poller): 179 posts: median 6.0 min, 90th pct 10.4 min, max 22.1 min
- Posts known to the model: 12161 (latest 2026-12-31 13:28:42.797000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 45 | 0.098 | 0.16 | 0.129 | 0.05 | - | 0.16/0.18 |  |
| 160+ | 45 | 0.000 | 0.03 | 0.015 | - | - | 0.01/0.03 | fair outside 3-97% |
| 80-99 | 45 | 0.300 | 0.17 | 0.235 | - | 0.31 | 0.15/0.18 |  |
| 60-79 | 45 | 0.513 | 0.49 | 0.501 | 0.43 | - | 0.52/0.55 |  |
| 140-159 | 45 | 0.002 | - | 0.002 | - | - | 0.01/0.03 | fair outside 3-97% |
| 120-139 | 45 | 0.013 | 0.02 | 0.016 | - | - | 0.01/0.05 | fair outside 3-97% |
| 100-119 | 45 | 0.075 | 0.08 | 0.077 | - | 0.15 | 0.08/0.09 |  |
