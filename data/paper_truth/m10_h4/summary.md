# Truth Social weekly paper market-making - 10-minute version, faster-adapting model (half-life 4 days)

_Updated 2026-12-16 18:06 UTC. Paper only: nothing is traded._

Rules: bid fair-7c / offer fair+7c on every range; fair = half model, half last trade; no quotes for 30 min after a post; reduce-only after 85% of the week; 5 per fill, 25 per range.

## Settled weeks

**0 weeks, 0 contracts, P&L $0.00**
Backtest expectation (43 weeks, 10-minute version): +4.9c per contract, about $9 a week, 67% of weeks profitable, ~57% round trips. Expect live results to come in lower.

| week | result | fills | contracts | round trips | P&L |
|---|---|---|---|---|---|

## Open positions (marked at current fair value)

| range | position | fair now |
|---|---|---|
| KXTRUTHSOCIAL-26DEC19-B89 | -15 | 0.0414 |
| KXTRUTHSOCIAL-26DEC19-T60 | +25 | 0.8004 |

Open weeks marked to fair: $17.59

## Health

- Feed: last good poll 0.1 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-13: feed 5, Kalshi 5; 2026-12-14: feed 1, Kalshi 1; 2026-12-15: feed 0, Kalshi 0)
- Posts in the last 30 min: 4
- Feed delay (2-minute poller): 3 posts: median 2.6 min, 90th pct 2.8 min, max 2.9 min
- Feed delay (10-minute poller): 7 posts: median 2.3 min, 90th pct 9.5 min, max 10.5 min
- Posts known to the model: 11991 (latest 2026-12-16 13:05:56.874000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 11 | 0.951 | 0.65 | 0.800 | - | - | 0.63/0.7 | 4 new post(s) in the last 30 min |
| 160+ | 11 | 0.000 | 0.01 | 0.005 | - | - | 0.01/0.02 | 4 new post(s) in the last 30 min |
| 80-99 | 11 | 0.003 | 0.08 | 0.041 | - | - | 0.08/0.09 | 4 new post(s) in the last 30 min |
| 60-79 | 11 | 0.046 | 0.18 | 0.113 | - | - | 0.17/0.2 | 4 new post(s) in the last 30 min |
| 140-159 | 11 | 0.000 | 0.02 | 0.010 | - | - | 0.01/0.02 | 4 new post(s) in the last 30 min |
| 120-139 | 11 | 0.000 | 0.01 | 0.005 | - | - | 0.01/0.02 | 4 new post(s) in the last 30 min |
| 100-119 | 11 | 0.000 | 0.03 | 0.015 | - | - | 0.03/0.04 | 4 new post(s) in the last 30 min |
