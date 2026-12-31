# Truth Social weekly paper market-making - 10-minute version, faster-adapting model (half-life 4 days)

_Updated 2026-12-31 13:49 UTC. Paper only: nothing is traded._

Rules: bid fair-7c / offer fair+7c on every range; fair = half model, half last trade; no quotes for 30 min after a post; reduce-only after 85% of the week; 5 per fill, 25 per range.

## Settled weeks

**2 weeks, 180 contracts, P&L $17.50 (9.7c per contract), round trips 50%**
Backtest expectation (43 weeks, 10-minute version): +4.9c per contract, about $9 a week, 67% of weeks profitable, ~57% round trips. Expect live results to come in lower.

| week | result | fills | contracts | round trips | P&L |
|---|---|---|---|---|---|
| KXTRUTHSOCIAL-26DEC26 | 80-99 | 15 | 65 | 0.769 | $-12.00 |
| KXTRUTHSOCIAL-26DEC19 | <60 | 28 | 115 | 0.348 | $29.50 |

## Open positions (marked at current fair value)

| range | position | fair now |
|---|---|---|
| KXTRUTHSOCIAL-27JAN02-B109 | -11 | 0.0231 |
| KXTRUTHSOCIAL-27JAN02-B69 | +20 | 0.5102 |
| KXTRUTHSOCIAL-27JAN02-B89 | +7 | 0.1863 |
| KXTRUTHSOCIAL-27JAN02-T60 | +25 | 0.2206 |

Open weeks marked to fair: $4.40

## Health

- Feed: last good poll 0.1 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-28: feed 19, Kalshi 19; 2026-12-29: feed 12, Kalshi 12; 2026-12-30: feed 4, Kalshi 4)
- Posts in the last 30 min: 0
- Feed delay (2-minute poller): 176 posts: median 1.9 min, 90th pct 2.9 min, max 11.5 min
- Feed delay (10-minute poller): 176 posts: median 6.0 min, 90th pct 10.3 min, max 18.3 min
- Posts known to the model: 12158 (latest 2026-12-30 21:53:58.710000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 42 | 0.261 | 0.18 | 0.221 | - | 0.30 | 0.16/0.2 |  |
| 160+ | 42 | 0.000 | 0.03 | 0.015 | - | - | 0.03/0.04 | fair outside 3-97% |
| 80-99 | 42 | 0.163 | 0.21 | 0.186 | 0.11 | 0.26 | 0.2/0.21 |  |
| 60-79 | 42 | 0.550 | 0.47 | 0.510 | 0.44 | 0.59 | 0.48/0.49 |  |
| 140-159 | 42 | 0.000 | - | 0.000 | - | - | 0.01/0.03 | fair outside 3-97% |
| 120-139 | 42 | 0.002 | - | 0.002 | - | - | 0.03/0.04 | fair outside 3-97% |
| 100-119 | 42 | 0.023 | - | 0.023 | - | - | 0.06/0.07 | fair outside 3-97% |
