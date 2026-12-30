# Truth Social weekly paper market-making - 10-minute version

_Updated 2026-12-30 01:46 UTC. Paper only: nothing is traded._

Rules: bid fair-7c / offer fair+7c on every range; fair = half model, half last trade; no quotes for 30 min after a post; reduce-only after 85% of the week; 5 per fill, 25 per range.

## Settled weeks

**2 weeks, 219 contracts, P&L $-40.42 (-18.5c per contract), round trips 64%**
Backtest expectation (43 weeks, 10-minute version): +4.9c per contract, about $9 a week, 67% of weeks profitable, ~57% round trips. Expect live results to come in lower.

| week | result | fills | contracts | round trips | P&L |
|---|---|---|---|---|---|
| KXTRUTHSOCIAL-26DEC26 | 80-99 | 8 | 40 | 0.0 | $-19.34 |
| KXTRUTHSOCIAL-26DEC19 | <60 | 45 | 179 | 0.787 | $-21.08 |

## Open positions (marked at current fair value)

| range | position | fair now |
|---|---|---|
| KXTRUTHSOCIAL-27JAN02-B109 | +6 | 0.1829 |
| KXTRUTHSOCIAL-27JAN02-B69 | -25 | 0.3274 |
| KXTRUTHSOCIAL-27JAN02-B89 | +18 | 0.3311 |
| KXTRUTHSOCIAL-27JAN02-T60 | -25 | 0.0556 |

Open weeks marked to fair: $9.63

## Health

- Feed: last good poll 0.0 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-26: feed 1, Kalshi 1; 2026-12-27: feed 7, Kalshi 7; 2026-12-28: feed 19, Kalshi 19)
- Posts in the last 30 min: 0
- Feed delay (2-minute poller): 170 posts: median 1.8 min, 90th pct 2.8 min, max 11.5 min
- Feed delay (10-minute poller): 170 posts: median 5.8 min, 90th pct 10.4 min, max 18.3 min
- Posts known to the model: 12152 (latest 2026-12-29 16:48:48.636000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 36 | 0.031 | 0.08 | 0.056 | - | - | 0.07/0.08 |  |
| 160+ | 36 | 0.004 | 0.05 | 0.027 | - | - | 0.05/0.06 | fair outside 3-97% |
| 80-99 | 36 | 0.382 | 0.28 | 0.331 | 0.26 | 0.41 | 0.28/0.29 |  |
| 60-79 | 36 | 0.275 | 0.38 | 0.327 | 0.25 | - | 0.38/0.39 |  |
| 140-159 | 36 | 0.018 | 0.04 | 0.029 | - | - | 0.04/0.05 | fair outside 3-97% |
| 120-139 | 36 | 0.073 | 0.07 | 0.072 | - | 0.15 | 0.07/0.08 |  |
| 100-119 | 36 | 0.216 | 0.15 | 0.183 | 0.11 | 0.26 | 0.15/0.16 |  |
