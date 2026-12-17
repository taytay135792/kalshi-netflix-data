# Truth Social weekly paper market-making - 10-minute version

_Updated 2026-12-17 13:38 UTC. Paper only: nothing is traded._

Rules: bid fair-7c / offer fair+7c on every range; fair = half model, half last trade; no quotes for 30 min after a post; reduce-only after 85% of the week; 5 per fill, 25 per range.

## Settled weeks

**0 weeks, 0 contracts, P&L $0.00**
Backtest expectation (43 weeks, 10-minute version): +4.9c per contract, about $9 a week, 67% of weeks profitable, ~57% round trips. Expect live results to come in lower.

| week | result | fills | contracts | round trips | P&L |
|---|---|---|---|---|---|

## Open positions (marked at current fair value)

| range | position | fair now |
|---|---|---|
| KXTRUTHSOCIAL-26DEC19-B109 | +22 | 0.0683 |
| KXTRUTHSOCIAL-26DEC19-B129 | +15 | 0.0188 |
| KXTRUTHSOCIAL-26DEC19-B69 | -20 | 0.35 |
| KXTRUTHSOCIAL-26DEC19-B89 | +1 | 0.1747 |
| KXTRUTHSOCIAL-26DEC19-T60 | -11 | 0.4007 |

Open weeks marked to fair: $-11.85

## Health

- Feed: last good poll 0.1 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-14: feed 1, Kalshi 1; 2026-12-15: feed 0, Kalshi 0; 2026-12-16: feed 13, Kalshi 13)
- Posts in the last 30 min: 1
- Feed delay (2-minute poller): 24 posts: median 1.9 min, 90th pct 2.8 min, max 3.2 min
- Feed delay (10-minute poller): 24 posts: median 3.9 min, 90th pct 9.7 min, max 10.7 min
- Posts known to the model: 12008 (latest 2026-12-17 08:18:41.259000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 28 | 0.322 | 0.48 | 0.401 | - | - | 0.48/0.51 | 1 new post(s) in the last 30 min |
| 160+ | 28 | 0.001 | 0.01 | 0.005 | - | - | 0.01/0.02 | 1 new post(s) in the last 30 min |
| 80-99 | 28 | 0.199 | 0.15 | 0.175 | - | - | 0.15/0.19 | 1 new post(s) in the last 30 min |
| 60-79 | 28 | 0.390 | 0.31 | 0.350 | - | - | 0.27/0.31 | 1 new post(s) in the last 30 min |
| 140-159 | 28 | 0.004 | 0.01 | 0.007 | - | - | 0.01/0.02 | 1 new post(s) in the last 30 min |
| 120-139 | 28 | 0.018 | 0.02 | 0.019 | - | - | 0.01/0.02 | 1 new post(s) in the last 30 min |
| 100-119 | 28 | 0.067 | 0.07 | 0.068 | - | - | 0.05/0.07 | 1 new post(s) in the last 30 min |
