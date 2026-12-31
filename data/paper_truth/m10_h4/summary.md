# Truth Social weekly paper market-making - 10-minute version, faster-adapting model (half-life 4 days)

_Updated 2026-12-31 19:40 UTC. Paper only: nothing is traded._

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
| KXTRUTHSOCIAL-27JAN02-B109 | -11 | 0.0512 |
| KXTRUTHSOCIAL-27JAN02-B69 | +20 | 0.5612 |
| KXTRUTHSOCIAL-27JAN02-B89 | +7 | 0.1832 |
| KXTRUTHSOCIAL-27JAN02-T60 | +25 | 0.1536 |

Open weeks marked to fair: $3.41

## Health

- Feed: last good poll 0.1 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-28: feed 19, Kalshi 19; 2026-12-29: feed 12, Kalshi 12; 2026-12-30: feed 4, Kalshi 4)
- Posts in the last 30 min: 2
- Feed delay (2-minute poller): 181 posts: median 1.9 min, 90th pct 3.1 min, max 14.2 min
- Feed delay (10-minute poller): 181 posts: median 6.1 min, 90th pct 10.4 min, max 22.1 min
- Posts known to the model: 12163 (latest 2026-12-31 14:19:24.731000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 47 | 0.147 | 0.16 | 0.154 | - | - | 0.11/0.14 | 2 new post(s) in the last 30 min |
| 160+ | 47 | 0.000 | - | 0.000 | - | - | 0.01/0.03 | 2 new post(s) in the last 30 min |
| 80-99 | 47 | 0.196 | 0.17 | 0.183 | - | - | 0.17/0.21 | 2 new post(s) in the last 30 min |
| 60-79 | 47 | 0.632 | 0.49 | 0.561 | - | - | 0.53/0.55 | 2 new post(s) in the last 30 min |
| 140-159 | 47 | 0.000 | - | 0.000 | - | - | 0.01/0.03 | 2 new post(s) in the last 30 min |
| 120-139 | 47 | 0.002 | - | 0.002 | - | - | 0.01/0.04 | 2 new post(s) in the last 30 min |
| 100-119 | 47 | 0.022 | 0.08 | 0.051 | - | - | 0.08/0.09 | 2 new post(s) in the last 30 min |
