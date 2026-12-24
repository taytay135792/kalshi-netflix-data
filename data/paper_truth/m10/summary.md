# Truth Social weekly paper market-making - 10-minute version

_Updated 2026-12-24 04:55 UTC. Paper only: nothing is traded._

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
| KXTRUTHSOCIAL-26DEC26-B89 | -25 | 0.2301 |

Open weeks marked to fair: $0.40

## Health

- Feed: last good poll 0.0 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-20: feed 27, Kalshi 27; 2026-12-21: feed 8, Kalshi 8; 2026-12-22: feed 32, Kalshi 32)
- Posts in the last 30 min: 0
- Feed delay (2-minute poller): 121 posts: median 1.8 min, 90th pct 2.8 min, max 11.5 min
- Feed delay (10-minute poller): 121 posts: median 6.0 min, 90th pct 10.3 min, max 18.3 min
- Posts known to the model: 12103 (latest 2026-12-23 20:19:09.202000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 73 | 0.000 | 0.01 | 0.005 | - | - | /0.01 | fair outside 3-97% |
| 160+ | 73 | 0.041 | 0.08 | 0.060 | - | 0.14 | 0.07/0.08 |  |
| 80-99 | 73 | 0.150 | 0.31 | 0.230 | 0.16 | - | 0.26/0.29 |  |
| 60-79 | 73 | 0.001 | 0.02 | 0.011 | - | - | 0.01/0.02 | fair outside 3-97% |
| 140-159 | 73 | 0.115 | - | 0.115 | 0.04 | 0.19 | 0.1/0.11 |  |
| 120-139 | 73 | 0.291 | 0.21 | 0.251 | 0.18 | 0.33 | 0.21/0.23 |  |
| 100-119 | 73 | 0.402 | 0.35 | 0.376 | 0.30 | 0.45 | 0.35/0.37 |  |
