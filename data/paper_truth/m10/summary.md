# Truth Social weekly paper market-making - 10-minute version

_Updated 2026-12-16 15:45 UTC. Paper only: nothing is traded._

Rules: bid fair-7c / offer fair+7c on every range; fair = half model, half last trade; no quotes for 30 min after a post; reduce-only after 85% of the week; 5 per fill, 25 per range.

## Settled weeks

**0 weeks, 0 contracts, P&L $0.00**
Backtest expectation (43 weeks, 10-minute version): +4.9c per contract, about $9 a week, 67% of weeks profitable, ~57% round trips. Expect live results to come in lower.

| week | result | fills | contracts | round trips | P&L |
|---|---|---|---|---|---|

## Open positions (marked at current fair value)

| range | position | fair now |
|---|---|---|
| KXTRUTHSOCIAL-26DEC19-B109 | +22 | 0.0424 |
| KXTRUTHSOCIAL-26DEC19-B129 | +15 | 0.0159 |
| KXTRUTHSOCIAL-26DEC19-B69 | -25 | 0.2432 |
| KXTRUTHSOCIAL-26DEC19-B89 | +1 | 0.1233 |
| KXTRUTHSOCIAL-26DEC19-T60 | -25 | 0.5786 |

Open weeks marked to fair: $-13.36

## Health

- Feed: last good poll 0.1 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-13: feed 5, Kalshi 5; 2026-12-14: feed 1, Kalshi 1; 2026-12-15: feed 0, Kalshi 0)
- Posts in the last 30 min: 1
- Feed delay (2-minute poller): 3 posts: median 2.6 min, 90th pct 2.8 min, max 2.9 min
- Feed delay (10-minute poller): 3 posts: median 8.8 min, 90th pct 10.1 min, max 10.5 min
- Posts known to the model: 11987 (latest 2026-12-16 10:17:03.236000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 7 | 0.507 | 0.65 | 0.579 | - | - | 0.65/0.66 | 1 new post(s) in the last 30 min |
| 160+ | 7 | 0.001 | 0.02 | 0.010 | - | - | 0.01/0.02 | 1 new post(s) in the last 30 min |
| 80-99 | 7 | 0.137 | 0.11 | 0.123 | - | - | 0.1/0.11 | 1 new post(s) in the last 30 min |
| 60-79 | 7 | 0.296 | 0.19 | 0.243 | - | - | 0.18/0.19 | 1 new post(s) in the last 30 min |
| 140-159 | 7 | 0.003 | 0.02 | 0.011 | - | - | 0.02/0.03 | 1 new post(s) in the last 30 min |
| 120-139 | 7 | 0.012 | 0.02 | 0.016 | - | - | 0.02/0.03 | 1 new post(s) in the last 30 min |
| 100-119 | 7 | 0.045 | 0.04 | 0.042 | - | - | 0.04/0.05 | 1 new post(s) in the last 30 min |
