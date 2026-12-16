# Truth Social weekly paper market-making - 10-minute version, faster-adapting model (half-life 4 days)

_Updated 2026-12-16 19:06 UTC. Paper only: nothing is traded._

Rules: bid fair-7c / offer fair+7c on every range; fair = half model, half last trade; no quotes for 30 min after a post; reduce-only after 85% of the week; 5 per fill, 25 per range.

## Settled weeks

**0 weeks, 0 contracts, P&L $0.00**
Backtest expectation (43 weeks, 10-minute version): +4.9c per contract, about $9 a week, 67% of weeks profitable, ~57% round trips. Expect live results to come in lower.

| week | result | fills | contracts | round trips | P&L |
|---|---|---|---|---|---|

## Open positions (marked at current fair value)

| range | position | fair now |
|---|---|---|
| KXTRUTHSOCIAL-26DEC19-B89 | -15 | 0.0518 |
| KXTRUTHSOCIAL-26DEC19-T60 | +25 | 0.7848 |

Open weeks marked to fair: $17.04

## Health

- Feed: last good poll 0.1 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-13: feed 5, Kalshi 5; 2026-12-14: feed 1, Kalshi 1; 2026-12-15: feed 0, Kalshi 0)
- Posts in the last 30 min: 2
- Feed delay (2-minute poller): 9 posts: median 1.8 min, 90th pct 2.6 min, max 2.9 min
- Feed delay (10-minute poller): 9 posts: median 3.5 min, 90th pct 9.1 min, max 10.5 min
- Posts known to the model: 11993 (latest 2026-12-16 13:43:16.211000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 13 | 0.940 | 0.63 | 0.785 | - | - | 0.62/0.65 | 2 new post(s) in the last 30 min |
| 160+ | 13 | 0.000 | 0.02 | 0.010 | - | - | 0.01/0.02 | 2 new post(s) in the last 30 min |
| 80-99 | 13 | 0.004 | 0.1 | 0.052 | - | - | 0.09/0.1 | 2 new post(s) in the last 30 min |
| 60-79 | 13 | 0.057 | 0.2 | 0.128 | - | - | 0.19/0.2 | 2 new post(s) in the last 30 min |
| 140-159 | 13 | 0.000 | 0.02 | 0.010 | - | - | 0.01/0.02 | 2 new post(s) in the last 30 min |
| 120-139 | 13 | 0.000 | 0.01 | 0.005 | - | - | 0.01/0.02 | 2 new post(s) in the last 30 min |
| 100-119 | 13 | 0.000 | 0.04 | 0.020 | - | - | 0.03/0.04 | 2 new post(s) in the last 30 min |
