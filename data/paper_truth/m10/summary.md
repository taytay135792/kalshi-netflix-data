# Truth Social weekly paper market-making - 10-minute version

_Updated 2026-12-25 13:39 UTC. Paper only: nothing is traded._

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
| KXTRUTHSOCIAL-26DEC26-B109 | +5 | 0.3307 |
| KXTRUTHSOCIAL-26DEC26-B89 | -25 | 0.5364 |
| KXTRUTHSOCIAL-26DEC26-T160 | -10 | 0.0121 |

Open weeks marked to fair: $-6.22

## Health

- Feed: last good poll 0.0 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-22: feed 32, Kalshi 32; 2026-12-23: feed 6, Kalshi 6; 2026-12-24: feed 2, Kalshi 2)
- Posts in the last 30 min: 0
- Feed delay (2-minute poller): 124 posts: median 1.9 min, 90th pct 2.8 min, max 11.5 min
- Feed delay (10-minute poller): 124 posts: median 6.0 min, 90th pct 10.3 min, max 18.3 min
- Posts known to the model: 12106 (latest 2026-12-25 06:00:20.124000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 76 | 0.000 | - | 0.000 | - | - | /0.01 | fair outside 3-97% |
| 160+ | 76 | 0.004 | 0.02 | 0.012 | - | - | 0.02/0.03 | fair outside 3-97% |
| 80-99 | 76 | 0.523 | 0.55 | 0.536 | 0.46 | - | 0.53/0.55 |  |
| 60-79 | 76 | 0.020 | 0.02 | 0.020 | - | - | 0.01/0.02 | fair outside 3-97% |
| 140-159 | 76 | 0.019 | 0.04 | 0.030 | - | - | 0.04/0.05 | fair outside 3-97% |
| 120-139 | 76 | 0.093 | 0.09 | 0.091 | 0.02 | 0.17 | 0.09/0.1 |  |
| 100-119 | 76 | 0.341 | 0.32 | 0.331 | 0.26 | 0.41 | 0.32/0.34 |  |
