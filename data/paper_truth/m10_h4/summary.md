# Truth Social weekly paper market-making - 10-minute version, faster-adapting model (half-life 4 days)

_Updated 2026-12-27 15:00 UTC. Paper only: nothing is traded._

Rules: bid fair-7c / offer fair+7c on every range; fair = half model, half last trade; no quotes for 30 min after a post; reduce-only after 85% of the week; 5 per fill, 25 per range.

## Settled weeks

**1 weeks, 115 contracts, P&L $29.50 (25.7c per contract), round trips 35%**
Backtest expectation (43 weeks, 10-minute version): +4.9c per contract, about $9 a week, 67% of weeks profitable, ~57% round trips. Expect live results to come in lower.

| week | result | fills | contracts | round trips | P&L |
|---|---|---|---|---|---|
| KXTRUTHSOCIAL-26DEC19 | <60 | 28 | 115 | 0.348 | $29.50 |

## Open positions (marked at current fair value)

| range | position | fair now |
|---|---|---|
| KXTRUTHSOCIAL-26DEC26-B109 | +5 | ? |
| KXTRUTHSOCIAL-26DEC26-T160 | -10 | ? |

Open weeks marked to fair: $-12.00

## Health

- Feed: last good poll 0.0 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-24: feed 2, Kalshi 2; 2026-12-25: feed 10, Kalshi 10; 2026-12-26: feed 1, Kalshi 1)
- Posts in the last 30 min: 0
- Feed delay (2-minute poller): 134 posts: median 1.9 min, 90th pct 2.8 min, max 11.5 min
- Feed delay (10-minute poller): 134 posts: median 6.1 min, 90th pct 10.4 min, max 18.3 min
- Posts known to the model: 12116 (latest 2026-12-26 21:12:12.779000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 0 | 0.441 | - | 0.441 | 0.32 | 0.52 | 0.28/0.33 |  |
| 160+ | 0 | 0.000 | - | 0.000 | - | - | 0.06/0.12 | fair outside 3-97% |
| 80-99 | 0 | 0.156 | - | 0.156 | 0.08 | 0.23 | 0.09/0.24 |  |
| 60-79 | 0 | 0.355 | - | 0.355 | 0.25 | 0.43 | 0.16/0.26 |  |
| 140-159 | 0 | 0.001 | - | 0.001 | - | - | 0.05/0.13 | fair outside 3-97% |
| 120-139 | 0 | 0.007 | - | 0.007 | - | - | 0.05/0.16 | fair outside 3-97% |
| 100-119 | 0 | 0.040 | - | 0.040 | - | 0.12 | 0.06/0.21 |  |
