# Truth Social weekly paper market-making - 2-minute version

_Updated 2027-01-01 15:50 UTC. Paper only: nothing is traded._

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
| KXTRUTHSOCIAL-27JAN02-B109 | +6 | 0.0553 |
| KXTRUTHSOCIAL-27JAN02-B69 | -17 | 0.6088 |
| KXTRUTHSOCIAL-27JAN02-B89 | +25 | 0.1763 |
| KXTRUTHSOCIAL-27JAN02-T60 | -25 | 0.1549 |

Open weeks marked to fair: $-6.31

## Health

- Feed: last good poll 0.1 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-29: feed 12, Kalshi 12; 2026-12-30: feed 4, Kalshi 4; 2026-12-31: feed 8, Kalshi 8)
- Posts in the last 30 min: 0
- Feed delay (2-minute poller): 185 posts: median 1.9 min, 90th pct 3.1 min, max 15.1 min
- Feed delay (10-minute poller): 185 posts: median 6.1 min, 90th pct 10.5 min, max 22.1 min
- Posts known to the model: 12167 (latest 2027-01-01 09:26:05.848000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 51 | 0.155 | - | 0.155 | 0.08 | - | 0.18/0.25 |  |
| 160+ | 51 | 0.000 | - | 0.000 | - | - | /0.02 | fair outside 3-97% |
| 80-99 | 51 | 0.193 | 0.16 | 0.176 | - | 0.25 | 0.14/0.16 |  |
| 60-79 | 51 | 0.618 | 0.6 | 0.609 | 0.53 | 0.68 | 0.53/0.59 |  |
| 140-159 | 51 | 0.000 | 0.02 | 0.010 | - | - | /0.02 | fair outside 3-97% |
| 120-139 | 51 | 0.004 | 0.02 | 0.012 | - | - | 0.01/0.04 | fair outside 3-97% |
| 100-119 | 51 | 0.031 | 0.08 | 0.055 | - | 0.13 | 0.05/0.08 |  |
