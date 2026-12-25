# Truth Social weekly paper market-making - 10-minute version

_Updated 2026-12-25 04:28 UTC. Paper only: nothing is traded._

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
| KXTRUTHSOCIAL-26DEC26-B109 | +5 | 0.3811 |
| KXTRUTHSOCIAL-26DEC26-B89 | -25 | 0.4536 |
| KXTRUTHSOCIAL-26DEC26-T160 | -10 | 0.0179 |

Open weeks marked to fair: $-3.95

## Health

- Feed: last good poll 0.0 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-21: feed 8, Kalshi 8; 2026-12-22: feed 32, Kalshi 32; 2026-12-23: feed 6, Kalshi 6)
- Posts in the last 30 min: 0
- Feed delay (2-minute poller): 123 posts: median 1.9 min, 90th pct 2.8 min, max 11.5 min
- Feed delay (10-minute poller): 123 posts: median 6.0 min, 90th pct 10.4 min, max 18.3 min
- Posts known to the model: 12105 (latest 2026-12-24 19:07:33.191000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 75 | 0.000 | 0.01 | 0.005 | - | - | /0.01 | fair outside 3-97% |
| 160+ | 75 | 0.006 | 0.03 | 0.018 | - | - | 0.02/0.03 | fair outside 3-97% |
| 80-99 | 75 | 0.407 | 0.5 | 0.454 | 0.38 | - | 0.49/0.5 |  |
| 60-79 | 75 | 0.008 | 0.02 | 0.014 | - | - | 0.01/0.02 | fair outside 3-97% |
| 140-159 | 75 | 0.029 | 0.05 | 0.040 | - | 0.11 | 0.04/0.05 |  |
| 120-139 | 75 | 0.137 | 0.15 | 0.143 | 0.07 | 0.22 | 0.09/0.1 |  |
| 100-119 | 75 | 0.412 | 0.35 | 0.381 | 0.31 | 0.46 | 0.33/0.35 |  |
