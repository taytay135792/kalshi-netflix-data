# Truth Social weekly paper market-making - 10-minute version

_Updated 2026-12-28 15:53 UTC. Paper only: nothing is traded._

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
| KXTRUTHSOCIAL-27JAN02-B109 | +6 | 0.2144 |
| KXTRUTHSOCIAL-27JAN02-B69 | -12 | 0.2324 |
| KXTRUTHSOCIAL-27JAN02-B89 | +18 | 0.2788 |
| KXTRUTHSOCIAL-27JAN02-T60 | -25 | 0.0807 |

Open weeks marked to fair: $9.42

## Health

- Feed: last good poll 0.1 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-25: feed 10, Kalshi 10; 2026-12-26: feed 1, Kalshi 1; 2026-12-27: feed 7, Kalshi 7)
- Posts in the last 30 min: 0
- Feed delay (2-minute poller): 156 posts: median 1.8 min, 90th pct 2.8 min, max 11.5 min
- Feed delay (10-minute poller): 156 posts: median 6.0 min, 90th pct 10.4 min, max 18.3 min
- Posts known to the model: 12138 (latest 2026-12-28 08:29:13.233000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 22 | 0.031 | 0.13 | 0.081 | 0.01 | - | 0.08/0.13 |  |
| 160+ | 22 | 0.016 | 0.08 | 0.048 | - | 0.12 | 0.06/0.08 |  |
| 80-99 | 22 | 0.328 | 0.23 | 0.279 | 0.20 | 0.35 | 0.23/0.24 |  |
| 60-79 | 22 | 0.195 | 0.27 | 0.232 | 0.16 | 0.31 | 0.27/0.29 |  |
| 140-159 | 22 | 0.045 | 0.04 | 0.042 | - | 0.12 | 0.04/0.05 |  |
| 120-139 | 22 | 0.127 | 0.08 | 0.103 | 0.03 | 0.18 | 0.08/0.09 |  |
| 100-119 | 22 | 0.259 | 0.17 | 0.214 | 0.14 | 0.29 | 0.17/0.19 |  |
