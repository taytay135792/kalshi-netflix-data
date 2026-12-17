# Truth Social weekly paper market-making - 10-minute version

_Updated 2026-12-17 21:59 UTC. Paper only: nothing is traded._

Rules: bid fair-7c / offer fair+7c on every range; fair = half model, half last trade; no quotes for 30 min after a post; reduce-only after 85% of the week; 5 per fill, 25 per range.

## Settled weeks

**0 weeks, 0 contracts, P&L $0.00**
Backtest expectation (43 weeks, 10-minute version): +4.9c per contract, about $9 a week, 67% of weeks profitable, ~57% round trips. Expect live results to come in lower.

| week | result | fills | contracts | round trips | P&L |
|---|---|---|---|---|---|

## Open positions (marked at current fair value)

| range | position | fair now |
|---|---|---|
| KXTRUTHSOCIAL-26DEC19-B109 | +22 | 0.0306 |
| KXTRUTHSOCIAL-26DEC19-B129 | +15 | 0.0077 |
| KXTRUTHSOCIAL-26DEC19-B69 | -20 | 0.3483 |
| KXTRUTHSOCIAL-26DEC19-B89 | +1 | 0.1195 |
| KXTRUTHSOCIAL-26DEC19-T60 | -25 | 0.4984 |

Open weeks marked to fair: $-14.32

## Health

- Feed: last good poll 0.0 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-14: feed 1, Kalshi 1; 2026-12-15: feed 0, Kalshi 0; 2026-12-16: feed 13, Kalshi 13)
- Posts in the last 30 min: 0
- Feed delay (2-minute poller): 26 posts: median 1.9 min, 90th pct 2.7 min, max 3.2 min
- Feed delay (10-minute poller): 26 posts: median 4.6 min, 90th pct 9.4 min, max 10.7 min
- Posts known to the model: 12010 (latest 2026-12-17 15:34:32.610000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 30 | 0.427 | 0.57 | 0.498 | 0.42 | - | 0.52/0.57 |  |
| 160+ | 30 | 0.000 | 0.01 | 0.005 | - | - | 0.01/0.02 | fair outside 3-97% |
| 80-99 | 30 | 0.139 | 0.1 | 0.119 | 0.04 | 0.19 | 0.09/0.13 |  |
| 60-79 | 30 | 0.397 | 0.3 | 0.348 | 0.27 | 0.42 | 0.31/0.35 |  |
| 140-159 | 30 | 0.001 | 0.01 | 0.005 | - | - | 0.01/0.02 | fair outside 3-97% |
| 120-139 | 30 | 0.005 | 0.01 | 0.008 | - | - | 0.01/0.02 | fair outside 3-97% |
| 100-119 | 30 | 0.031 | 0.03 | 0.031 | - | 0.11 | 0.03/0.05 |  |
