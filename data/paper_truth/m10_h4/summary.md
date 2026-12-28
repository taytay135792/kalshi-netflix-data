# Truth Social weekly paper market-making - 10-minute version, faster-adapting model (half-life 4 days)

_Updated 2026-12-28 05:52 UTC. Paper only: nothing is traded._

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
| KXTRUTHSOCIAL-27JAN02-T60 | +7 | 0.3765 |

Open weeks marked to fair: $0.36

## Health

- Feed: last good poll 0.1 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-25: feed 10, Kalshi 10; 2026-12-26: feed 1, Kalshi 1; 2026-12-27: feed 7, Kalshi 7)
- Posts in the last 30 min: 3
- Feed delay (2-minute poller): 144 posts: median 1.8 min, 90th pct 2.8 min, max 11.5 min
- Feed delay (10-minute poller): 144 posts: median 6.0 min, 90th pct 10.4 min, max 18.3 min
- Posts known to the model: 12126 (latest 2026-12-28 00:31:20.474000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 10 | 0.413 | 0.34 | 0.377 | - | - | 0.33/0.34 | 3 new post(s) in the last 30 min |
| 160+ | 10 | 0.000 | 0.05 | 0.025 | - | - | 0.05/0.06 | 3 new post(s) in the last 30 min |
| 80-99 | 10 | 0.161 | 0.18 | 0.170 | - | - | 0.17/0.18 | 3 new post(s) in the last 30 min |
| 60-79 | 10 | 0.378 | 0.28 | 0.329 | - | - | 0.28/0.29 | 3 new post(s) in the last 30 min |
| 140-159 | 10 | 0.001 | 0.04 | 0.021 | - | - | 0.04/0.05 | 3 new post(s) in the last 30 min |
| 120-139 | 10 | 0.007 | 0.05 | 0.029 | - | - | 0.05/0.06 | 3 new post(s) in the last 30 min |
| 100-119 | 10 | 0.040 | 0.11 | 0.075 | - | - | 0.1/0.12 | 3 new post(s) in the last 30 min |
