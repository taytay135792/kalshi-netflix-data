# Truth Social weekly paper market-making - 10-minute version

_Updated 2026-12-30 23:28 UTC. Paper only: nothing is traded._

Rules: bid fair-7c / offer fair+7c on every range; fair = half model, half last trade; no quotes for 30 min after a post; reduce-only after 85% of the week; 5 per fill, 25 per range.

## Settled weeks

**2 weeks, 219 contracts, P&L $-40.42 (-18.5c per contract), round trips 64%**
Backtest expectation (43 weeks, 10-minute version): +4.9c per contract, about $9 a week, 67% of weeks profitable, ~57% round trips. Expect live results to come in lower.

| week | result | fills | contracts | round trips | P&L |
|---|---|---|---|---|---|
| KXTRUTHSOCIAL-26DEC26 | 80-99 | 8 | 40 | 0.0 | $-19.34 |
| KXTRUTHSOCIAL-26DEC19 | <60 | 45 | 179 | 0.787 | $-21.08 |

## Open positions (marked at current fair value)

| range | position | fair now |
|---|---|---|
| KXTRUTHSOCIAL-27JAN02-B109 | +6 | 0.1248 |
| KXTRUTHSOCIAL-27JAN02-B69 | -25 | 0.4331 |
| KXTRUTHSOCIAL-27JAN02-B89 | +23 | 0.2844 |
| KXTRUTHSOCIAL-27JAN02-T60 | -25 | 0.1024 |

Open weeks marked to fair: $4.93

## Health

- Feed: last good poll 0.0 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-27: feed 7, Kalshi 7; 2026-12-28: feed 19, Kalshi 19; 2026-12-29: feed 12, Kalshi 12)
- Posts in the last 30 min: 2
- Feed delay (2-minute poller): 175 posts: median 1.9 min, 90th pct 2.9 min, max 11.5 min
- Feed delay (10-minute poller): 175 posts: median 6.0 min, 90th pct 10.3 min, max 18.3 min
- Posts known to the model: 12157 (latest 2026-12-30 17:58:40.177000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 41 | 0.055 | 0.15 | 0.102 | - | - | 0.12/0.17 | 2 new post(s) in the last 30 min |
| 160+ | 41 | 0.001 | 0.02 | 0.011 | - | - | 0.02/0.04 | 2 new post(s) in the last 30 min |
| 80-99 | 41 | 0.369 | 0.2 | 0.284 | - | - | 0.19/0.2 | 2 new post(s) in the last 30 min |
| 60-79 | 41 | 0.396 | 0.47 | 0.433 | - | - | 0.46/0.48 | 2 new post(s) in the last 30 min |
| 140-159 | 41 | 0.006 | 0.02 | 0.013 | - | - | 0.02/0.04 | 2 new post(s) in the last 30 min |
| 120-139 | 41 | 0.033 | 0.04 | 0.037 | - | - | 0.04/0.05 | 2 new post(s) in the last 30 min |
| 100-119 | 41 | 0.140 | 0.11 | 0.125 | - | - | 0.11/0.12 | 2 new post(s) in the last 30 min |
