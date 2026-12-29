# Truth Social weekly paper market-making - 10-minute version, faster-adapting model (half-life 4 days)

_Updated 2026-12-29 21:35 UTC. Paper only: nothing is traded._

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
| KXTRUTHSOCIAL-27JAN02-B109 | -6 | 0.1367 |
| KXTRUTHSOCIAL-27JAN02-B69 | +25 | 0.3818 |
| KXTRUTHSOCIAL-27JAN02-B89 | +7 | 0.3224 |
| KXTRUTHSOCIAL-27JAN02-T60 | +25 | 0.0751 |

Open weeks marked to fair: $-2.91

## Health

- Feed: last good poll 0.1 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-26: feed 1, Kalshi 1; 2026-12-27: feed 7, Kalshi 7; 2026-12-28: feed 19, Kalshi 19)
- Posts in the last 30 min: 0
- Feed delay (2-minute poller): 169 posts: median 1.8 min, 90th pct 2.8 min, max 11.5 min
- Feed delay (10-minute poller): 169 posts: median 5.8 min, 90th pct 10.4 min, max 18.3 min
- Posts known to the model: 12151 (latest 2026-12-29 14:23:39.779000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 35 | 0.070 | 0.08 | 0.075 | - | 0.15 | 0.07/0.08 |  |
| 160+ | 35 | 0.000 | - | 0.000 | - | - | 0.05/0.06 | fair outside 3-97% |
| 80-99 | 35 | 0.365 | 0.28 | 0.322 | 0.25 | 0.40 | 0.26/0.3 |  |
| 60-79 | 35 | 0.413 | 0.35 | 0.382 | - | 0.46 | 0.36/0.39 |  |
| 140-159 | 35 | 0.003 | - | 0.003 | - | - | 0.04/0.05 | fair outside 3-97% |
| 120-139 | 35 | 0.024 | - | 0.024 | - | - | 0.07/0.08 | fair outside 3-97% |
| 100-119 | 35 | 0.123 | 0.15 | 0.137 | 0.06 | 0.21 | 0.15/0.16 |  |
