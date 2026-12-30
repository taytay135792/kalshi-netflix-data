# Truth Social weekly paper market-making - 2-minute version

_Updated 2026-12-30 15:05 UTC. Paper only: nothing is traded._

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
| KXTRUTHSOCIAL-27JAN02-B109 | +6 | 0.1717 |
| KXTRUTHSOCIAL-27JAN02-B69 | -25 | 0.3677 |
| KXTRUTHSOCIAL-27JAN02-B89 | +1 | 0.3176 |
| KXTRUTHSOCIAL-27JAN02-T60 | -25 | 0.0817 |

Open weeks marked to fair: $3.20

## Health

- Feed: last good poll 0.1 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-27: feed 7, Kalshi 7; 2026-12-28: feed 19, Kalshi 19; 2026-12-29: feed 12, Kalshi 12)
- Posts in the last 30 min: 0
- Feed delay (2-minute poller): 173 posts: median 1.9 min, 90th pct 2.9 min, max 11.5 min
- Feed delay (10-minute poller): 173 posts: median 5.9 min, 90th pct 10.4 min, max 18.3 min
- Posts known to the model: 12155 (latest 2026-12-30 08:49:53.454000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 39 | 0.043 | 0.12 | 0.082 | 0.01 | - | 0.09/0.11 |  |
| 160+ | 39 | 0.003 | 0.05 | 0.026 | - | - | 0.03/0.05 | fair outside 3-97% |
| 80-99 | 39 | 0.375 | 0.26 | 0.318 | 0.24 | 0.39 | 0.25/0.26 |  |
| 60-79 | 39 | 0.326 | 0.41 | 0.368 | 0.29 | - | 0.4/0.41 |  |
| 140-159 | 39 | 0.013 | 0.04 | 0.027 | - | - | 0.02/0.04 | fair outside 3-97% |
| 120-139 | 39 | 0.057 | 0.07 | 0.063 | - | 0.14 | 0.04/0.06 |  |
| 100-119 | 39 | 0.183 | 0.16 | 0.172 | 0.10 | 0.25 | 0.13/0.14 |  |
