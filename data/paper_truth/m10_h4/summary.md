# Truth Social weekly paper market-making - 10-minute version, faster-adapting model (half-life 4 days)

_Updated 2026-12-30 23:08 UTC. Paper only: nothing is traded._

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
| KXTRUTHSOCIAL-27JAN02-B109 | -11 | 0.0876 |
| KXTRUTHSOCIAL-27JAN02-B69 | +20 | 0.4957 |
| KXTRUTHSOCIAL-27JAN02-B89 | +7 | 0.2477 |
| KXTRUTHSOCIAL-27JAN02-T60 | +25 | 0.1291 |

Open weeks marked to fair: $1.54

## Health

- Feed: last good poll 0.1 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-27: feed 7, Kalshi 7; 2026-12-28: feed 19, Kalshi 19; 2026-12-29: feed 12, Kalshi 12)
- Posts in the last 30 min: 2
- Feed delay (2-minute poller): 175 posts: median 1.9 min, 90th pct 2.9 min, max 11.5 min
- Feed delay (10-minute poller): 175 posts: median 6.0 min, 90th pct 10.3 min, max 18.3 min
- Posts known to the model: 12157 (latest 2026-12-30 17:58:40.177000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 41 | 0.108 | 0.15 | 0.129 | - | - | 0.11/0.16 | 2 new post(s) in the last 30 min |
| 160+ | 41 | 0.000 | 0.02 | 0.010 | - | - | 0.02/0.04 | 2 new post(s) in the last 30 min |
| 80-99 | 41 | 0.295 | 0.2 | 0.248 | - | - | 0.19/0.2 | 2 new post(s) in the last 30 min |
| 60-79 | 41 | 0.521 | 0.47 | 0.496 | - | - | 0.45/0.49 | 2 new post(s) in the last 30 min |
| 140-159 | 41 | 0.001 | 0.02 | 0.011 | - | - | 0.02/0.04 | 2 new post(s) in the last 30 min |
| 120-139 | 41 | 0.009 | 0.04 | 0.024 | - | - | 0.04/0.05 | 2 new post(s) in the last 30 min |
| 100-119 | 41 | 0.065 | 0.11 | 0.088 | - | - | 0.11/0.12 | 2 new post(s) in the last 30 min |
