# Truth Social weekly paper market-making - 10-minute version, faster-adapting model (half-life 4 days)

_Updated 2027-01-01 20:02 UTC. Paper only: nothing is traded._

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
| KXTRUTHSOCIAL-27JAN02-B109 | -11 | 0.0366 |
| KXTRUTHSOCIAL-27JAN02-B69 | +25 | 0.6414 |
| KXTRUTHSOCIAL-27JAN02-B89 | +7 | 0.1042 |
| KXTRUTHSOCIAL-27JAN02-T60 | +25 | 0.2627 |

Open weeks marked to fair: $7.93

## Health

- Feed: last good poll 0.1 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-29: feed 12, Kalshi 12; 2026-12-30: feed 4, Kalshi 4; 2026-12-31: feed 8, Kalshi 8)
- Posts in the last 30 min: 0
- Feed delay (2-minute poller): 186 posts: median 1.9 min, 90th pct 3.2 min, max 15.1 min
- Feed delay (10-minute poller): 186 posts: median 6.1 min, 90th pct 10.5 min, max 22.1 min
- Posts known to the model: 12168 (latest 2027-01-01 13:32:40.791000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 52 | 0.266 | 0.26 | 0.263 | - | 0.34 | 0.21/0.27 |  |
| 160+ | 52 | 0.000 | - | 0.000 | - | - | /0.02 | fair outside 3-97% |
| 80-99 | 52 | 0.068 | 0.14 | 0.104 | 0.03 | 0.18 | 0.14/0.16 |  |
| 60-79 | 52 | 0.663 | 0.62 | 0.641 | - | 0.72 | 0.55/0.61 |  |
| 140-159 | 52 | 0.000 | - | 0.000 | - | - | /0.01 | fair outside 3-97% |
| 120-139 | 52 | 0.000 | - | 0.000 | - | - | /0.02 | fair outside 3-97% |
| 100-119 | 52 | 0.003 | 0.07 | 0.037 | - | 0.11 | 0.04/0.07 |  |
