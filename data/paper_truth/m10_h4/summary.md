# Truth Social weekly paper market-making - 10-minute version, faster-adapting model (half-life 4 days)

_Updated 2026-12-29 01:43 UTC. Paper only: nothing is traded._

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
| KXTRUTHSOCIAL-27JAN02-B109 | -6 | 0.1131 |
| KXTRUTHSOCIAL-27JAN02-B69 | +25 | 0.4059 |
| KXTRUTHSOCIAL-27JAN02-B89 | +7 | 0.2551 |
| KXTRUTHSOCIAL-27JAN02-T60 | +25 | 0.1667 |

Open weeks marked to fair: $-0.35

## Health

- Feed: last good poll 0.1 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-25: feed 10, Kalshi 10; 2026-12-26: feed 1, Kalshi 1; 2026-12-27: feed 7, Kalshi 7)
- Posts in the last 30 min: 1
- Feed delay (2-minute poller): 160 posts: median 1.8 min, 90th pct 2.9 min, max 11.5 min
- Feed delay (10-minute poller): 160 posts: median 6.0 min, 90th pct 10.4 min, max 18.3 min
- Posts known to the model: 12142 (latest 2026-12-28 20:23:38.954000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 26 | 0.203 | 0.13 | 0.167 | - | - | 0.13/0.14 | 1 new post(s) in the last 30 min |
| 160+ | 26 | 0.000 | 0.05 | 0.025 | - | - | 0.05/0.06 | 1 new post(s) in the last 30 min |
| 80-99 | 26 | 0.250 | 0.26 | 0.255 | - | - | 0.26/0.27 | 1 new post(s) in the last 30 min |
| 60-79 | 26 | 0.482 | 0.33 | 0.406 | - | - | 0.32/0.33 | 1 new post(s) in the last 30 min |
| 140-159 | 26 | 0.001 | 0.04 | 0.020 | - | - | 0.04/0.05 | 1 new post(s) in the last 30 min |
| 120-139 | 26 | 0.008 | 0.07 | 0.039 | - | - | 0.07/0.08 | 1 new post(s) in the last 30 min |
| 100-119 | 26 | 0.056 | 0.17 | 0.113 | - | - | 0.17/0.18 | 1 new post(s) in the last 30 min |
