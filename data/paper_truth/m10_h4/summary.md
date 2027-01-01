# Truth Social weekly paper market-making - 10-minute version, faster-adapting model (half-life 4 days)

_Updated 2027-01-01 02:31 UTC. Paper only: nothing is traded._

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
| KXTRUTHSOCIAL-27JAN02-B109 | -11 | 0.0137 |
| KXTRUTHSOCIAL-27JAN02-B69 | +20 | 0.6306 |
| KXTRUTHSOCIAL-27JAN02-B89 | +7 | 0.1559 |
| KXTRUTHSOCIAL-27JAN02-T60 | +25 | 0.1762 |

Open weeks marked to fair: $5.59

## Health

- Feed: last good poll 0.1 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-28: feed 19, Kalshi 19; 2026-12-29: feed 12, Kalshi 12; 2026-12-30: feed 4, Kalshi 4)
- Posts in the last 30 min: 0
- Feed delay (2-minute poller): 183 posts: median 1.9 min, 90th pct 3.1 min, max 15.1 min
- Feed delay (10-minute poller): 183 posts: median 6.1 min, 90th pct 10.5 min, max 22.1 min
- Posts known to the model: 12165 (latest 2026-12-31 18:47:42.169000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 49 | 0.172 | 0.18 | 0.176 | - | 0.25 | 0.12/0.17 |  |
| 160+ | 49 | 0.000 | - | 0.000 | - | - | 0.01/0.02 | fair outside 3-97% |
| 80-99 | 49 | 0.152 | 0.16 | 0.156 | 0.08 | 0.23 | 0.15/0.17 |  |
| 60-79 | 49 | 0.661 | 0.6 | 0.631 | 0.56 | 0.71 | 0.6/0.64 |  |
| 140-159 | 49 | 0.000 | - | 0.000 | - | - | 0.01/0.02 | fair outside 3-97% |
| 120-139 | 49 | 0.001 | - | 0.001 | - | - | 0.01/0.02 | fair outside 3-97% |
| 100-119 | 49 | 0.014 | - | 0.014 | - | - | 0.06/0.08 | fair outside 3-97% |
