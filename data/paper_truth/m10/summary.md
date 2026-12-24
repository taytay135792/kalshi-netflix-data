# Truth Social weekly paper market-making - 10-minute version

_Updated 2026-12-24 23:08 UTC. Paper only: nothing is traded._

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
| KXTRUTHSOCIAL-26DEC26-B109 | +5 | 0.3869 |
| KXTRUTHSOCIAL-26DEC26-B89 | -25 | 0.3886 |
| KXTRUTHSOCIAL-26DEC26-T160 | -10 | 0.0187 |

Open weeks marked to fair: $-2.31

## Health

- Feed: last good poll 0.0 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-21: feed 8, Kalshi 8; 2026-12-22: feed 32, Kalshi 32; 2026-12-23: feed 6, Kalshi 6)
- Posts in the last 30 min: 0
- Feed delay (2-minute poller): 122 posts: median 1.9 min, 90th pct 2.8 min, max 11.5 min
- Feed delay (10-minute poller): 122 posts: median 5.9 min, 90th pct 10.3 min, max 18.3 min
- Posts known to the model: 12104 (latest 2026-12-24 07:04:17.523000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 74 | 0.000 | - | 0.000 | - | - | /0.01 | fair outside 3-97% |
| 160+ | 74 | 0.007 | 0.03 | 0.019 | - | - | 0.03/0.05 | fair outside 3-97% |
| 80-99 | 74 | 0.357 | 0.42 | 0.389 | 0.31 | - | 0.41/0.42 |  |
| 60-79 | 74 | 0.006 | 0.02 | 0.013 | - | - | 0.01/0.02 | fair outside 3-97% |
| 140-159 | 74 | 0.036 | 0.07 | 0.053 | - | 0.13 | 0.06/0.07 |  |
| 120-139 | 74 | 0.159 | 0.16 | 0.160 | 0.08 | 0.23 | 0.15/0.16 |  |
| 100-119 | 74 | 0.434 | 0.34 | 0.387 | 0.31 | 0.46 | 0.34/0.35 |  |
