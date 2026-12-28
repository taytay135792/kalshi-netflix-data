# Truth Social weekly paper market-making - 10-minute version, faster-adapting model (half-life 4 days)

_Updated 2026-12-28 14:02 UTC. Paper only: nothing is traded._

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
| KXTRUTHSOCIAL-27JAN02-B109 | -6 | 0.1238 |
| KXTRUTHSOCIAL-27JAN02-B69 | +10 | 0.3525 |
| KXTRUTHSOCIAL-27JAN02-B89 | +7 | 0.2643 |
| KXTRUTHSOCIAL-27JAN02-T60 | +25 | 0.1499 |

Open weeks marked to fair: $-2.82

## Health

- Feed: last good poll 0.1 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-25: feed 10, Kalshi 10; 2026-12-26: feed 1, Kalshi 1; 2026-12-27: feed 7, Kalshi 7)
- Posts in the last 30 min: 0
- Feed delay (2-minute poller): 156 posts: median 1.8 min, 90th pct 2.8 min, max 11.5 min
- Feed delay (10-minute poller): 156 posts: median 6.0 min, 90th pct 10.4 min, max 18.3 min
- Posts known to the model: 12138 (latest 2026-12-28 08:29:13.233000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 22 | 0.170 | 0.13 | 0.150 | - | 0.22 | 0.09/0.11 |  |
| 160+ | 22 | 0.000 | 0.09 | 0.045 | - | 0.12 | 0.07/0.09 |  |
| 80-99 | 22 | 0.289 | 0.24 | 0.264 | 0.19 | 0.34 | 0.23/0.24 |  |
| 60-79 | 22 | 0.435 | 0.27 | 0.352 | 0.28 | 0.43 | 0.27/0.3 |  |
| 140-159 | 22 | 0.002 | - | 0.002 | - | - | 0.04/0.05 | fair outside 3-97% |
| 120-139 | 22 | 0.016 | 0.09 | 0.053 | - | 0.13 | 0.08/0.09 |  |
| 100-119 | 22 | 0.088 | 0.16 | 0.124 | 0.05 | 0.20 | 0.17/0.18 |  |
