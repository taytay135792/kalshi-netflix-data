# Truth Social weekly paper market-making - 2-minute version

_Updated 2027-01-01 14:20 UTC. Paper only: nothing is traded._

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
| KXTRUTHSOCIAL-27JAN02-B109 | +6 | 0.0564 |
| KXTRUTHSOCIAL-27JAN02-B69 | -17 | 0.5971 |
| KXTRUTHSOCIAL-27JAN02-B89 | +25 | 0.1795 |
| KXTRUTHSOCIAL-27JAN02-T60 | -25 | 0.1695 |

Open weeks marked to fair: $-6.39

## Health

- Feed: last good poll 0.1 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-29: feed 12, Kalshi 12; 2026-12-30: feed 4, Kalshi 4; 2026-12-31: feed 8, Kalshi 8)
- Posts in the last 30 min: 0
- Feed delay (2-minute poller): 184 posts: median 1.9 min, 90th pct 3.2 min, max 15.1 min
- Feed delay (10-minute poller): 184 posts: median 6.1 min, 90th pct 10.5 min, max 22.1 min
- Posts known to the model: 12166 (latest 2026-12-31 21:35:04.364000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 50 | 0.179 | 0.16 | 0.170 | 0.09 | - | 0.19/0.26 |  |
| 160+ | 50 | 0.000 | - | 0.000 | - | - | /0.02 | fair outside 3-97% |
| 80-99 | 50 | 0.189 | 0.17 | 0.179 | - | 0.25 | 0.13/0.17 |  |
| 60-79 | 50 | 0.594 | 0.6 | 0.597 | 0.52 | 0.67 | 0.53/0.6 |  |
| 140-159 | 50 | 0.001 | 0.02 | 0.010 | - | - | /0.02 | fair outside 3-97% |
| 120-139 | 50 | 0.004 | 0.02 | 0.012 | - | - | 0.01/0.05 | fair outside 3-97% |
| 100-119 | 50 | 0.033 | 0.08 | 0.056 | - | 0.13 | 0.05/0.08 |  |
