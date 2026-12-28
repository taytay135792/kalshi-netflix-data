# Truth Social weekly paper market-making - 10-minute version

_Updated 2026-12-28 04:42 UTC. Paper only: nothing is traded._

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
| KXTRUTHSOCIAL-27JAN02-B109 | +6 | 0.1493 |
| KXTRUTHSOCIAL-27JAN02-B89 | +11 | 0.2422 |
| KXTRUTHSOCIAL-27JAN02-T60 | -23 | 0.2264 |

Open weeks marked to fair: $2.84

## Health

- Feed: last good poll 0.0 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-24: feed 2, Kalshi 2; 2026-12-25: feed 10, Kalshi 10; 2026-12-26: feed 1, Kalshi 1)
- Posts in the last 30 min: 0
- Feed delay (2-minute poller): 141 posts: median 1.8 min, 90th pct 2.8 min, max 11.5 min
- Feed delay (10-minute poller): 141 posts: median 6.1 min, 90th pct 10.4 min, max 18.3 min
- Posts known to the model: 12123 (latest 2026-12-27 21:05:35.698000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 7 | 0.113 | 0.34 | 0.226 | 0.15 | 0.35 | 0.34/0.35 |  |
| 160+ | 7 | 0.009 | 0.05 | 0.029 | - | - | 0.05/0.06 | fair outside 3-97% |
| 80-99 | 7 | 0.304 | 0.18 | 0.242 | 0.17 | 0.32 | 0.18/0.19 |  |
| 60-79 | 7 | 0.280 | 0.29 | 0.285 | 0.21 | 0.36 | 0.27/0.28 |  |
| 140-159 | 7 | 0.026 | 0.04 | 0.033 | - | 0.11 | 0.04/0.05 |  |
| 120-139 | 7 | 0.080 | 0.05 | 0.065 | - | 0.14 | 0.05/0.06 |  |
| 100-119 | 7 | 0.189 | 0.11 | 0.149 | 0.07 | 0.22 | 0.11/0.12 |  |
