# Truth Social weekly paper market-making - 10-minute version, faster-adapting model (half-life 4 days)

_Updated 2027-01-01 03:31 UTC. Paper only: nothing is traded._

Rules: bid fair-7c / offer fair+7c on every range; fair = half model, half last trade; no quotes for 30 min after a post; reduce-only after 85% of the week; 5 per fill, 25 per range.

## Settled weeks

**2 weeks, 180 contracts, P&L $17.50 (9.7c per contract), round trips 50%**
Backtest expectation (43 weeks, 10-minute version): +4.9c per contract, about $9 a week, 67% of weeks profitable, ~57% round trips. Expect live results to come in lower.

| week | result | fills | contracts | round trips | P&L |
|---|---|---|---|---|---|
| KXTRUTHSOCIAL-26DEC26 | 80-99 | 15 | 65 | 0.769 | $-12.00 |
| KXTRUTHSOCIAL-26DEC19 | <60 | 28 | 115 | 0.348 | $29.50 |

## Open positions (marked at current fair value)

| range | position | fair now |
|---|---|---|
| KXTRUTHSOCIAL-27JAN02-B109 | -11 | 0.0149 |
| KXTRUTHSOCIAL-27JAN02-B69 | +20 | 0.6421 |
| KXTRUTHSOCIAL-27JAN02-B89 | +7 | 0.1764 |
| KXTRUTHSOCIAL-27JAN02-T60 | +25 | 0.1386 |

Open weeks marked to fair: $5.01

## Health

- Feed: last good poll 0.1 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-28: feed 19, Kalshi 19; 2026-12-29: feed 12, Kalshi 12; 2026-12-30: feed 4, Kalshi 4)
- Posts in the last 30 min: 0
- Feed delay (2-minute poller): 184 posts: median 1.9 min, 90th pct 3.2 min, max 15.1 min
- Feed delay (10-minute poller): 184 posts: median 6.1 min, 90th pct 10.5 min, max 22.1 min
- Posts known to the model: 12166 (latest 2026-12-31 21:35:04.364000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 50 | 0.147 | 0.13 | 0.139 | - | 0.21 | 0.11/0.15 |  |
| 160+ | 50 | 0.000 | - | 0.000 | - | - | 0.01/0.02 | fair outside 3-97% |
| 80-99 | 50 | 0.163 | 0.19 | 0.176 | 0.10 | 0.25 | 0.17/0.19 |  |
| 60-79 | 50 | 0.674 | 0.61 | 0.642 | 0.57 | 0.72 | 0.6/0.64 |  |
| 140-159 | 50 | 0.000 | - | 0.000 | - | - | 0.01/0.02 | fair outside 3-97% |
| 120-139 | 50 | 0.001 | - | 0.001 | - | - | 0.01/0.02 | fair outside 3-97% |
| 100-119 | 50 | 0.015 | - | 0.015 | - | - | 0.05/0.07 | fair outside 3-97% |
