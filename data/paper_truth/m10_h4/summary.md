# Truth Social weekly paper market-making - 10-minute version, faster-adapting model (half-life 4 days)

_Updated 2027-01-01 20:42 UTC. Paper only: nothing is traded._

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
| KXTRUTHSOCIAL-27JAN02-B109 | -11 | 0.0365 |
| KXTRUTHSOCIAL-27JAN02-B69 | +25 | 0.6302 |
| KXTRUTHSOCIAL-27JAN02-B89 | +7 | 0.1051 |
| KXTRUTHSOCIAL-27JAN02-T60 | +25 | 0.218 |

Open weeks marked to fair: $6.54

## Health

- Feed: last good poll 0.1 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-29: feed 12, Kalshi 12; 2026-12-30: feed 4, Kalshi 4; 2026-12-31: feed 8, Kalshi 8)
- Posts in the last 30 min: 1
- Feed delay (2-minute poller): 186 posts: median 1.9 min, 90th pct 3.2 min, max 15.1 min
- Feed delay (10-minute poller): 186 posts: median 6.1 min, 90th pct 10.5 min, max 22.1 min
- Posts known to the model: 12169 (latest 2027-01-01 15:33:57.630000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 53 | 0.226 | 0.21 | 0.218 | - | - | 0.16/0.25 | 1 new post(s) in the last 30 min |
| 160+ | 53 | 0.000 | - | 0.000 | - | - | /0.02 | 1 new post(s) in the last 30 min |
| 80-99 | 53 | 0.070 | 0.14 | 0.105 | - | - | 0.14/0.16 | 1 new post(s) in the last 30 min |
| 60-79 | 53 | 0.700 | 0.56 | 0.630 | - | - | 0.58/0.64 | 1 new post(s) in the last 30 min |
| 140-159 | 53 | 0.000 | - | 0.000 | - | - | /0.01 | 1 new post(s) in the last 30 min |
| 120-139 | 53 | 0.000 | - | 0.000 | - | - | /0.02 | 1 new post(s) in the last 30 min |
| 100-119 | 53 | 0.003 | 0.07 | 0.036 | - | - | 0.04/0.07 | 1 new post(s) in the last 30 min |
