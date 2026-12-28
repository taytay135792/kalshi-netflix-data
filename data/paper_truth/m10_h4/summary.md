# Truth Social weekly paper market-making - 10-minute version, faster-adapting model (half-life 4 days)

_Updated 2026-12-28 18:43 UTC. Paper only: nothing is traded._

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
| KXTRUTHSOCIAL-27JAN02-B109 | -6 | 0.1302 |
| KXTRUTHSOCIAL-27JAN02-B69 | +25 | 0.3862 |
| KXTRUTHSOCIAL-27JAN02-B89 | +7 | 0.2855 |
| KXTRUTHSOCIAL-27JAN02-T60 | +25 | 0.1457 |

Open weeks marked to fair: $-1.26

## Health

- Feed: last good poll 0.1 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-25: feed 10, Kalshi 10; 2026-12-26: feed 1, Kalshi 1; 2026-12-27: feed 7, Kalshi 7)
- Posts in the last 30 min: 1
- Feed delay (2-minute poller): 158 posts: median 1.8 min, 90th pct 2.9 min, max 11.5 min
- Feed delay (10-minute poller): 158 posts: median 6.0 min, 90th pct 10.4 min, max 18.3 min
- Posts known to the model: 12140 (latest 2026-12-28 13:23:45.520000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 24 | 0.161 | 0.13 | 0.146 | - | - | 0.13/0.14 | 1 new post(s) in the last 30 min |
| 160+ | 24 | 0.000 | 0.05 | 0.025 | - | - | 0.05/0.06 | 1 new post(s) in the last 30 min |
| 80-99 | 24 | 0.291 | 0.28 | 0.285 | - | - | 0.26/0.27 | 1 new post(s) in the last 30 min |
| 60-79 | 24 | 0.452 | 0.32 | 0.386 | - | - | 0.31/0.32 | 1 new post(s) in the last 30 min |
| 140-159 | 24 | 0.002 | 0.04 | 0.021 | - | - | 0.04/0.05 | 1 new post(s) in the last 30 min |
| 120-139 | 24 | 0.013 | 0.08 | 0.047 | - | - | 0.07/0.08 | 1 new post(s) in the last 30 min |
| 100-119 | 24 | 0.081 | 0.18 | 0.130 | - | - | 0.17/0.18 | 1 new post(s) in the last 30 min |
