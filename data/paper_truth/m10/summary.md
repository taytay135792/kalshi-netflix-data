# Truth Social weekly paper market-making - 10-minute version

_Updated 2026-12-25 16:09 UTC. Paper only: nothing is traded._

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
| KXTRUTHSOCIAL-26DEC26-B109 | +5 | 0.3438 |
| KXTRUTHSOCIAL-26DEC26-B89 | -25 | 0.5396 |
| KXTRUTHSOCIAL-26DEC26-T160 | -10 | 0.0063 |

Open weeks marked to fair: $-6.17

## Health

- Feed: last good poll 0.0 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-22: feed 32, Kalshi 32; 2026-12-23: feed 6, Kalshi 6; 2026-12-24: feed 2, Kalshi 2)
- Posts in the last 30 min: 0
- Feed delay (2-minute poller): 126 posts: median 1.9 min, 90th pct 2.8 min, max 11.5 min
- Feed delay (10-minute poller): 126 posts: median 6.0 min, 90th pct 10.3 min, max 18.3 min
- Posts known to the model: 12108 (latest 2026-12-25 10:25:25.229000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 78 | 0.000 | - | 0.000 | - | - | /0.01 | fair outside 3-97% |
| 160+ | 78 | 0.003 | 0.01 | 0.006 | - | - | 0.01/0.02 | fair outside 3-97% |
| 80-99 | 78 | 0.519 | 0.56 | 0.540 | 0.46 | - | 0.54/0.56 |  |
| 60-79 | 78 | 0.005 | 0.01 | 0.007 | - | - | 0.01/0.02 | fair outside 3-97% |
| 140-159 | 78 | 0.015 | 0.04 | 0.028 | - | - | 0.04/0.05 | fair outside 3-97% |
| 120-139 | 78 | 0.090 | 0.09 | 0.090 | 0.01 | 0.16 | 0.09/0.1 |  |
| 100-119 | 78 | 0.368 | 0.32 | 0.344 | 0.27 | 0.42 | 0.32/0.34 |  |
