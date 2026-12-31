# Truth Social weekly paper market-making - 2-minute version

_Updated 2026-12-31 00:06 UTC. Paper only: nothing is traded._

Rules: bid fair-7c / offer fair+7c on every range; fair = half model, half last trade; no quotes for 30 min after a post; reduce-only after 85% of the week; 5 per fill, 25 per range.

## Settled weeks

**2 weeks, 169 contracts, P&L $-36.82 (-21.8c per contract), round trips 55%**
Backtest expectation (43 weeks, 10-minute version): +4.9c per contract, about $9 a week, 67% of weeks profitable, ~57% round trips. Expect live results to come in lower.

| week | result | fills | contracts | round trips | P&L |
|---|---|---|---|---|---|
| KXTRUTHSOCIAL-26DEC26 | 80-99 | 7 | 35 | 0.0 | $-17.57 |
| KXTRUTHSOCIAL-26DEC19 | <60 | 32 | 134 | 0.699 | $-19.25 |

## Open positions (marked at current fair value)

| range | position | fair now |
|---|---|---|
| KXTRUTHSOCIAL-27JAN02-B109 | +6 | 0.1212 |
| KXTRUTHSOCIAL-27JAN02-B69 | -25 | 0.4391 |
| KXTRUTHSOCIAL-27JAN02-B89 | +25 | 0.2805 |
| KXTRUTHSOCIAL-27JAN02-T60 | -25 | 0.1055 |

Open weeks marked to fair: $1.27

## Health

- Feed: last good poll 0.2 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-27: feed 7, Kalshi 7; 2026-12-28: feed 19, Kalshi 19; 2026-12-29: feed 12, Kalshi 12)
- Posts in the last 30 min: 0
- Feed delay (2-minute poller): 175 posts: median 1.9 min, 90th pct 2.9 min, max 11.5 min
- Feed delay (10-minute poller): 175 posts: median 6.0 min, 90th pct 10.3 min, max 18.3 min
- Posts known to the model: 12157 (latest 2026-12-30 17:58:40.177000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 41 | 0.061 | 0.15 | 0.105 | 0.03 | - | 0.11/0.17 |  |
| 160+ | 41 | 0.001 | 0.02 | 0.011 | - | - | 0.02/0.04 | fair outside 3-97% |
| 80-99 | 41 | 0.361 | 0.2 | 0.281 | - | 0.36 | 0.19/0.25 |  |
| 60-79 | 41 | 0.408 | 0.47 | 0.439 | 0.36 | - | 0.46/0.5 |  |
| 140-159 | 41 | 0.005 | 0.02 | 0.013 | - | - | 0.02/0.04 | fair outside 3-97% |
| 120-139 | 41 | 0.031 | 0.04 | 0.035 | - | 0.11 | 0.04/0.05 |  |
| 100-119 | 41 | 0.132 | 0.11 | 0.121 | 0.05 | 0.20 | 0.11/0.12 |  |
