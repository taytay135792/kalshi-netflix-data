# Truth Social weekly paper market-making - 10-minute version, faster-adapting model (half-life 4 days)

_Updated 2026-12-31 18:20 UTC. Paper only: nothing is traded._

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
| KXTRUTHSOCIAL-27JAN02-B109 | -11 | 0.0429 |
| KXTRUTHSOCIAL-27JAN02-B69 | +20 | 0.5308 |
| KXTRUTHSOCIAL-27JAN02-B89 | +7 | 0.1515 |
| KXTRUTHSOCIAL-27JAN02-T60 | +25 | 0.2442 |

Open weeks marked to fair: $4.94

## Health

- Feed: last good poll 0.1 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-28: feed 19, Kalshi 19; 2026-12-29: feed 12, Kalshi 12; 2026-12-30: feed 4, Kalshi 4)
- Posts in the last 30 min: 0
- Feed delay (2-minute poller): 177 posts: median 1.9 min, 90th pct 2.9 min, max 11.5 min
- Feed delay (10-minute poller): 177 posts: median 5.9 min, 90th pct 10.3 min, max 18.3 min
- Posts known to the model: 12159 (latest 2026-12-31 09:05:36.861000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 43 | 0.269 | 0.22 | 0.244 | - | 0.32 | 0.18/0.22 |  |
| 160+ | 43 | 0.000 | 0.03 | 0.015 | - | - | 0.01/0.03 | fair outside 3-97% |
| 80-99 | 43 | 0.143 | 0.16 | 0.151 | 0.08 | 0.23 | 0.14/0.17 |  |
| 60-79 | 43 | 0.572 | 0.49 | 0.531 | 0.46 | 0.61 | 0.51/0.57 |  |
| 140-159 | 43 | 0.000 | - | 0.000 | - | - | 0.01/0.03 | fair outside 3-97% |
| 120-139 | 43 | 0.001 | 0.02 | 0.011 | - | - | 0.01/0.03 | fair outside 3-97% |
| 100-119 | 43 | 0.016 | 0.07 | 0.043 | - | 0.12 | 0.08/0.09 |  |
