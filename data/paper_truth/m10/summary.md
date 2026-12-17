# Truth Social weekly paper market-making - 10-minute version

_Updated 2026-12-17 22:39 UTC. Paper only: nothing is traded._

Rules: bid fair-7c / offer fair+7c on every range; fair = half model, half last trade; no quotes for 30 min after a post; reduce-only after 85% of the week; 5 per fill, 25 per range.

## Settled weeks

**0 weeks, 0 contracts, P&L $0.00**
Backtest expectation (43 weeks, 10-minute version): +4.9c per contract, about $9 a week, 67% of weeks profitable, ~57% round trips. Expect live results to come in lower.

| week | result | fills | contracts | round trips | P&L |
|---|---|---|---|---|---|

## Open positions (marked at current fair value)

| range | position | fair now |
|---|---|---|
| KXTRUTHSOCIAL-26DEC19-B109 | +22 | 0.0297 |
| KXTRUTHSOCIAL-26DEC19-B129 | +15 | 0.0076 |
| KXTRUTHSOCIAL-26DEC19-B69 | -20 | 0.3559 |
| KXTRUTHSOCIAL-26DEC19-B89 | +1 | 0.1119 |
| KXTRUTHSOCIAL-26DEC19-T60 | -25 | 0.4995 |

Open weeks marked to fair: $-14.53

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
| <60 | 30 | 0.439 | 0.56 | 0.499 | 0.42 | - | 0.54/0.57 |  |
| 160+ | 30 | 0.000 | 0.01 | 0.005 | - | - | 0.01/0.02 | fair outside 3-97% |
| 80-99 | 30 | 0.134 | 0.09 | 0.112 | 0.04 | 0.19 | 0.09/0.12 |  |
| 60-79 | 30 | 0.392 | 0.32 | 0.356 | 0.28 | 0.43 | 0.31/0.34 |  |
| 140-159 | 30 | 0.001 | 0.01 | 0.005 | - | - | 0.01/0.02 | fair outside 3-97% |
| 120-139 | 30 | 0.005 | 0.01 | 0.008 | - | - | 0.01/0.02 | fair outside 3-97% |
| 100-119 | 30 | 0.029 | 0.03 | 0.030 | - | - | 0.03/0.05 | fair outside 3-97% |
