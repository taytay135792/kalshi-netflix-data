# Truth Social weekly paper market-making - 10-minute version

_Updated 2026-12-31 00:58 UTC. Paper only: nothing is traded._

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
| KXTRUTHSOCIAL-27JAN02-B109 | +6 | 0.1195 |
| KXTRUTHSOCIAL-27JAN02-B69 | -25 | 0.4418 |
| KXTRUTHSOCIAL-27JAN02-B89 | +23 | 0.3035 |
| KXTRUTHSOCIAL-27JAN02-T60 | -25 | 0.1072 |

Open weeks marked to fair: $5.00

## Health

- Feed: last good poll 0.0 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-27: feed 7, Kalshi 7; 2026-12-28: feed 19, Kalshi 19; 2026-12-29: feed 12, Kalshi 12)
- Posts in the last 30 min: 0
- Feed delay (2-minute poller): 175 posts: median 1.9 min, 90th pct 2.9 min, max 11.5 min
- Feed delay (10-minute poller): 175 posts: median 6.0 min, 90th pct 10.3 min, max 18.3 min
- Posts known to the model: 12157 (latest 2026-12-30 17:58:40.177000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 41 | 0.064 | 0.15 | 0.107 | 0.03 | - | 0.11/0.17 |  |
| 160+ | 41 | 0.001 | 0.02 | 0.010 | - | - | 0.02/0.04 | fair outside 3-97% |
| 80-99 | 41 | 0.357 | 0.25 | 0.303 | 0.22 | 0.38 | 0.2/0.23 |  |
| 60-79 | 41 | 0.414 | 0.47 | 0.442 | 0.37 | - | 0.48/0.54 |  |
| 140-159 | 41 | 0.005 | 0.02 | 0.013 | - | - | 0.02/0.04 | fair outside 3-97% |
| 120-139 | 41 | 0.030 | - | 0.030 | - | - | 0.04/0.05 | fair outside 3-97% |
| 100-119 | 41 | 0.129 | 0.11 | 0.119 | 0.04 | 0.19 | 0.1/0.11 |  |
