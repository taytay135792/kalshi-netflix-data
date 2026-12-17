# Truth Social weekly paper market-making - 10-minute version

_Updated 2026-12-17 23:49 UTC. Paper only: nothing is traded._

Rules: bid fair-7c / offer fair+7c on every range; fair = half model, half last trade; no quotes for 30 min after a post; reduce-only after 85% of the week; 5 per fill, 25 per range.

## Settled weeks

**0 weeks, 0 contracts, P&L $0.00**
Backtest expectation (43 weeks, 10-minute version): +4.9c per contract, about $9 a week, 67% of weeks profitable, ~57% round trips. Expect live results to come in lower.

| week | result | fills | contracts | round trips | P&L |
|---|---|---|---|---|---|

## Open positions (marked at current fair value)

| range | position | fair now |
|---|---|---|
| KXTRUTHSOCIAL-26DEC19-B109 | +22 | 0.0274 |
| KXTRUTHSOCIAL-26DEC19-B129 | +15 | 0.0071 |
| KXTRUTHSOCIAL-26DEC19-B69 | -20 | 0.3464 |
| KXTRUTHSOCIAL-26DEC19-B89 | +1 | 0.099 |
| KXTRUTHSOCIAL-26DEC19-T60 | -25 | 0.5148 |

Open weeks marked to fair: $-14.79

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
| <60 | 30 | 0.479 | 0.55 | 0.515 | 0.44 | - | 0.55/0.58 |  |
| 160+ | 30 | 0.000 | 0.01 | 0.005 | - | - | 0.01/0.02 | fair outside 3-97% |
| 80-99 | 30 | 0.118 | 0.08 | 0.099 | 0.02 | 0.17 | 0.08/0.1 |  |
| 60-79 | 30 | 0.373 | 0.32 | 0.346 | 0.27 | 0.42 | 0.31/0.32 |  |
| 140-159 | 30 | 0.001 | 0.01 | 0.005 | - | - | 0.01/0.02 | fair outside 3-97% |
| 120-139 | 30 | 0.004 | 0.01 | 0.007 | - | - | 0.01/0.02 | fair outside 3-97% |
| 100-119 | 30 | 0.025 | 0.03 | 0.027 | - | - | 0.03/0.04 | fair outside 3-97% |
