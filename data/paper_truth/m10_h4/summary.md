# Truth Social weekly paper market-making - 10-minute version, faster-adapting model (half-life 4 days)

_Updated 2027-01-01 14:42 UTC. Paper only: nothing is traded._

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
| KXTRUTHSOCIAL-27JAN02-B109 | -11 | 0.0444 |
| KXTRUTHSOCIAL-27JAN02-B69 | +25 | 0.5853 |
| KXTRUTHSOCIAL-27JAN02-B89 | +7 | 0.1379 |
| KXTRUTHSOCIAL-27JAN02-T60 | +25 | 0.2021 |

Open weeks marked to fair: $5.16

## Health

- Feed: last good poll 0.1 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-29: feed 12, Kalshi 12; 2026-12-30: feed 4, Kalshi 4; 2026-12-31: feed 8, Kalshi 8)
- Posts in the last 30 min: 1
- Feed delay (2-minute poller): 185 posts: median 1.9 min, 90th pct 3.1 min, max 15.1 min
- Feed delay (10-minute poller): 185 posts: median 6.1 min, 90th pct 10.5 min, max 22.1 min
- Posts known to the model: 12167 (latest 2027-01-01 09:26:05.848000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 51 | 0.244 | 0.16 | 0.202 | - | - | 0.18/0.23 | 1 new post(s) in the last 30 min |
| 160+ | 51 | 0.000 | - | 0.000 | - | - | /0.02 | 1 new post(s) in the last 30 min |
| 80-99 | 51 | 0.106 | 0.17 | 0.138 | - | - | 0.14/0.16 | 1 new post(s) in the last 30 min |
| 60-79 | 51 | 0.641 | 0.53 | 0.585 | - | - | 0.54/0.6 | 1 new post(s) in the last 30 min |
| 140-159 | 51 | 0.000 | 0.02 | 0.010 | - | - | /0.02 | 1 new post(s) in the last 30 min |
| 120-139 | 51 | 0.001 | 0.02 | 0.010 | - | - | 0.01/0.04 | 1 new post(s) in the last 30 min |
| 100-119 | 51 | 0.009 | 0.08 | 0.044 | - | - | 0.05/0.08 | 1 new post(s) in the last 30 min |
