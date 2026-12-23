# Truth Social weekly paper market-making - 10-minute version

_Updated 2026-12-23 23:54 UTC. Paper only: nothing is traded._

Rules: bid fair-7c / offer fair+7c on every range; fair = half model, half last trade; no quotes for 30 min after a post; reduce-only after 85% of the week; 5 per fill, 25 per range.

## Settled weeks

**1 weeks, 179 contracts, P&L $-21.08 (-11.8c per contract), round trips 79%**
Backtest expectation (43 weeks, 10-minute version): +4.9c per contract, about $9 a week, 67% of weeks profitable, ~57% round trips. Expect live results to come in lower.

| week | result | fills | contracts | round trips | P&L |
|---|---|---|---|---|---|
| KXTRUTHSOCIAL-26DEC19 | <60 | 45 | 179 | 0.787 | $-21.08 |

## Open positions (marked at current fair value)

| range | position | fair now |
|---|---|---|
| KXTRUTHSOCIAL-26DEC26-B89 | -25 | 0.1966 |

Open weeks marked to fair: $1.24

## Health

- Feed: last good poll 0.0 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-20: feed 27, Kalshi 27; 2026-12-21: feed 8, Kalshi 8; 2026-12-22: feed 32, Kalshi 32)
- Posts in the last 30 min: 3
- Feed delay (2-minute poller): 120 posts: median 1.8 min, 90th pct 2.9 min, max 11.5 min
- Feed delay (10-minute poller): 120 posts: median 6.0 min, 90th pct 10.3 min, max 18.3 min
- Posts known to the model: 12102 (latest 2026-12-23 18:48:48.723000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 72 | 0.000 | - | 0.000 | - | - | /0.01 | 3 new post(s) in the last 30 min |
| 160+ | 72 | 0.046 | 0.08 | 0.063 | - | - | 0.07/0.08 | 3 new post(s) in the last 30 min |
| 80-99 | 72 | 0.133 | 0.26 | 0.197 | - | - | 0.26/0.3 | 3 new post(s) in the last 30 min |
| 60-79 | 72 | 0.001 | 0.01 | 0.005 | - | - | 0.01/0.02 | 3 new post(s) in the last 30 min |
| 140-159 | 72 | 0.124 | 0.09 | 0.107 | - | - | 0.08/0.09 | 3 new post(s) in the last 30 min |
| 120-139 | 72 | 0.303 | 0.19 | 0.246 | - | - | 0.18/0.21 | 3 new post(s) in the last 30 min |
| 100-119 | 72 | 0.393 | 0.35 | 0.372 | - | - | 0.34/0.36 | 3 new post(s) in the last 30 min |
