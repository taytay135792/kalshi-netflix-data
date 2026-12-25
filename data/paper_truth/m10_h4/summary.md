# Truth Social weekly paper market-making - 10-minute version, faster-adapting model (half-life 4 days)

_Updated 2026-12-25 12:19 UTC. Paper only: nothing is traded._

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
| KXTRUTHSOCIAL-26DEC26-B109 | +5 | 0.2909 |
| KXTRUTHSOCIAL-26DEC26-B89 | -25 | 0.5698 |
| KXTRUTHSOCIAL-26DEC26-T160 | -10 | 0.0017 |

Open weeks marked to fair: $-6.61

## Health

- Feed: last good poll 0.1 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-22: feed 32, Kalshi 32; 2026-12-23: feed 6, Kalshi 6; 2026-12-24: feed 2, Kalshi 2)
- Posts in the last 30 min: 0
- Feed delay (2-minute poller): 124 posts: median 1.9 min, 90th pct 2.8 min, max 11.5 min
- Feed delay (10-minute poller): 124 posts: median 6.0 min, 90th pct 10.3 min, max 18.3 min
- Posts known to the model: 12106 (latest 2026-12-25 06:00:20.124000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 76 | 0.000 | - | 0.000 | - | - | /0.01 | fair outside 3-97% |
| 160+ | 76 | 0.002 | - | 0.002 | - | - | 0.02/0.03 | fair outside 3-97% |
| 80-99 | 76 | 0.610 | 0.53 | 0.570 | 0.49 | - | 0.53/0.55 |  |
| 60-79 | 76 | 0.029 | 0.02 | 0.025 | - | - | 0.01/0.02 | fair outside 3-97% |
| 140-159 | 76 | 0.009 | - | 0.009 | - | - | 0.04/0.05 | fair outside 3-97% |
| 120-139 | 76 | 0.059 | - | 0.059 | - | 0.13 | 0.09/0.1 |  |
| 100-119 | 76 | 0.291 | - | 0.291 | 0.22 | 0.37 | 0.32/0.34 |  |
