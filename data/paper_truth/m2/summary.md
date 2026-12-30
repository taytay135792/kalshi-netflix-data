# Truth Social weekly paper market-making - 2-minute version

_Updated 2026-12-30 21:46 UTC. Paper only: nothing is traded._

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
| KXTRUTHSOCIAL-27JAN02-B109 | +6 | 0.1235 |
| KXTRUTHSOCIAL-27JAN02-B69 | -25 | 0.4587 |
| KXTRUTHSOCIAL-27JAN02-B89 | +25 | 0.2994 |
| KXTRUTHSOCIAL-27JAN02-T60 | -25 | 0.1082 |

Open weeks marked to fair: $1.20

## Health

- Feed: last good poll 0.2 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-27: feed 7, Kalshi 7; 2026-12-28: feed 19, Kalshi 19; 2026-12-29: feed 12, Kalshi 12)
- Posts in the last 30 min: 0
- Feed delay (2-minute poller): 173 posts: median 1.9 min, 90th pct 2.9 min, max 11.5 min
- Feed delay (10-minute poller): 173 posts: median 5.9 min, 90th pct 10.4 min, max 18.3 min
- Posts known to the model: 12155 (latest 2026-12-30 08:49:53.454000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 39 | 0.066 | 0.15 | 0.108 | 0.03 | - | 0.16/0.18 |  |
| 160+ | 39 | 0.001 | 0.02 | 0.011 | - | - | 0.02/0.04 | fair outside 3-97% |
| 80-99 | 39 | 0.359 | 0.24 | 0.299 | - | 0.37 | 0.19/0.23 |  |
| 60-79 | 39 | 0.398 | 0.52 | 0.459 | 0.38 | - | 0.42/0.47 |  |
| 140-159 | 39 | 0.006 | 0.02 | 0.013 | - | - | 0.02/0.04 | fair outside 3-97% |
| 120-139 | 39 | 0.033 | 0.04 | 0.037 | - | 0.11 | 0.04/0.06 |  |
| 100-119 | 39 | 0.137 | 0.11 | 0.123 | 0.05 | 0.20 | 0.11/0.12 |  |
