# Truth Social weekly paper market-making - 10-minute version, faster-adapting model (half-life 4 days)

_Updated 2026-12-28 09:13 UTC. Paper only: nothing is traded._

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
| KXTRUTHSOCIAL-27JAN02-B109 | -6 | 0.1262 |
| KXTRUTHSOCIAL-27JAN02-B69 | +5 | 0.3465 |
| KXTRUTHSOCIAL-27JAN02-B89 | +7 | 0.2726 |
| KXTRUTHSOCIAL-27JAN02-T60 | +25 | 0.1858 |

Open weeks marked to fair: $-2.25

## Health

- Feed: last good poll 0.1 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-25: feed 10, Kalshi 10; 2026-12-26: feed 1, Kalshi 1; 2026-12-27: feed 7, Kalshi 7)
- Posts in the last 30 min: 0
- Feed delay (2-minute poller): 155 posts: median 1.8 min, 90th pct 2.8 min, max 11.5 min
- Feed delay (10-minute poller): 155 posts: median 6.1 min, 90th pct 10.4 min, max 18.3 min
- Posts known to the model: 12137 (latest 2026-12-28 02:08:03.888000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 21 | 0.162 | 0.21 | 0.186 | - | 0.26 | 0.2/0.22 |  |
| 160+ | 21 | 0.001 | 0.05 | 0.025 | - | - | 0.05/0.06 | fair outside 3-97% |
| 80-99 | 21 | 0.295 | 0.25 | 0.273 | 0.20 | 0.35 | 0.22/0.24 |  |
| 60-79 | 21 | 0.413 | 0.28 | 0.346 | 0.27 | 0.42 | 0.28/0.31 |  |
| 140-159 | 21 | 0.004 | 0.04 | 0.022 | - | - | 0.04/0.06 | fair outside 3-97% |
| 120-139 | 21 | 0.023 | 0.08 | 0.051 | - | 0.13 | 0.08/0.09 |  |
| 100-119 | 21 | 0.102 | 0.15 | 0.126 | 0.05 | 0.20 | 0.14/0.17 |  |
