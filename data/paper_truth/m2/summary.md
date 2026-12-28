# Truth Social weekly paper market-making - 2-minute version

_Updated 2026-12-28 05:50 UTC. Paper only: nothing is traded._

Rules: bid fair-7c / offer fair+7c on every range; fair = half model, half last trade; no quotes for 30 min after a post; reduce-only after 85% of the week; 5 per fill, 25 per range.

## Settled weeks

**2 weeks, 169 contracts, P&L $-36.82 (-21.8c per contract), round trips 55%**
Backtest expectation (43 weeks, 10-minute version): +4.9c per contract, about $9 a week, 67% of weeks profitable, ~57% round trips. Expect live results to come in lower.

| week | result | fills | contracts | round trips | P&L |
|---|---|---|---|---|---|
| KXTRUTHSOCIAL-26DEC26 | 80-99 | 7 | 35 | 0.0 | $-17.57 |
| KXTRUTHSOCIAL-26DEC19 | <60 | 32 | 134 | 0.699 | $-19.25 |

## Open positions (marked at current fair value)

| range | position | fair now |
|---|---|---|
| KXTRUTHSOCIAL-27JAN02-B109 | +6 | 0.1501 |
| KXTRUTHSOCIAL-27JAN02-B89 | +1 | 0.2389 |
| KXTRUTHSOCIAL-27JAN02-T60 | -13 | 0.2247 |

Open weeks marked to fair: $1.55

## Health

- Feed: last good poll 0.2 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-25: feed 10, Kalshi 10; 2026-12-26: feed 1, Kalshi 1; 2026-12-27: feed 7, Kalshi 7)
- Posts in the last 30 min: 3
- Feed delay (2-minute poller): 144 posts: median 1.8 min, 90th pct 2.8 min, max 11.5 min
- Feed delay (10-minute poller): 144 posts: median 6.0 min, 90th pct 10.4 min, max 18.3 min
- Posts known to the model: 12126 (latest 2026-12-28 00:31:20.474000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 10 | 0.109 | 0.34 | 0.225 | - | - | 0.33/0.34 | 3 new post(s) in the last 30 min |
| 160+ | 10 | 0.013 | 0.05 | 0.032 | - | - | 0.05/0.06 | 3 new post(s) in the last 30 min |
| 80-99 | 10 | 0.298 | 0.18 | 0.239 | - | - | 0.17/0.19 | 3 new post(s) in the last 30 min |
| 60-79 | 10 | 0.273 | 0.28 | 0.276 | - | - | 0.28/0.29 | 3 new post(s) in the last 30 min |
| 140-159 | 10 | 0.031 | 0.04 | 0.035 | - | - | 0.04/0.05 | 3 new post(s) in the last 30 min |
| 120-139 | 10 | 0.086 | 0.05 | 0.068 | - | - | 0.05/0.06 | 3 new post(s) in the last 30 min |
| 100-119 | 10 | 0.190 | 0.11 | 0.150 | - | - | 0.1/0.12 | 3 new post(s) in the last 30 min |
