# Truth Social weekly paper market-making - 10-minute version

_Updated 2026-12-30 08:06 UTC. Paper only: nothing is traded._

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
| KXTRUTHSOCIAL-27JAN02-B109 | +6 | 0.2002 |
| KXTRUTHSOCIAL-27JAN02-B69 | -25 | 0.3574 |
| KXTRUTHSOCIAL-27JAN02-B89 | +18 | 0.3105 |
| KXTRUTHSOCIAL-27JAN02-T60 | -25 | 0.0808 |

Open weeks marked to fair: $7.98

## Health

- Feed: last good poll 0.0 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-27: feed 7, Kalshi 7; 2026-12-28: feed 19, Kalshi 19; 2026-12-29: feed 12, Kalshi 12)
- Posts in the last 30 min: 0
- Feed delay (2-minute poller): 172 posts: median 1.9 min, 90th pct 2.9 min, max 11.5 min
- Feed delay (10-minute poller): 172 posts: median 5.9 min, 90th pct 10.4 min, max 18.3 min
- Posts known to the model: 12154 (latest 2026-12-29 23:19:11.928000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 38 | 0.042 | 0.12 | 0.081 | 0.01 | - | 0.09/0.12 |  |
| 160+ | 38 | 0.007 | - | 0.007 | - | - | 0.03/0.05 | fair outside 3-97% |
| 80-99 | 38 | 0.361 | 0.26 | 0.310 | 0.24 | 0.39 | 0.24/0.26 |  |
| 60-79 | 38 | 0.295 | 0.42 | 0.357 | 0.28 | - | 0.41/0.42 |  |
| 140-159 | 38 | 0.021 | - | 0.021 | - | - | 0.02/0.03 | fair outside 3-97% |
| 120-139 | 38 | 0.074 | 0.06 | 0.067 | - | 0.14 | 0.05/0.07 |  |
| 100-119 | 38 | 0.200 | - | 0.200 | 0.13 | 0.28 | 0.15/0.16 |  |
