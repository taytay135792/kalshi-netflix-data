# Truth Social weekly paper market-making - 2-minute version

_Updated 2026-12-28 19:21 UTC. Paper only: nothing is traded._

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
| KXTRUTHSOCIAL-27JAN02-B109 | +6 | 0.2211 |
| KXTRUTHSOCIAL-27JAN02-B69 | -25 | 0.2525 |
| KXTRUTHSOCIAL-27JAN02-B89 | +1 | 0.3087 |
| KXTRUTHSOCIAL-27JAN02-T60 | -25 | 0.0788 |

Open weeks marked to fair: $6.44

## Health

- Feed: last good poll 0.1 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-25: feed 10, Kalshi 10; 2026-12-26: feed 1, Kalshi 1; 2026-12-27: feed 7, Kalshi 7)
- Posts in the last 30 min: 0
- Feed delay (2-minute poller): 158 posts: median 1.8 min, 90th pct 2.9 min, max 11.5 min
- Feed delay (10-minute poller): 158 posts: median 6.0 min, 90th pct 10.4 min, max 18.3 min
- Posts known to the model: 12140 (latest 2026-12-28 13:23:45.520000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 24 | 0.028 | 0.13 | 0.079 | - | - | 0.13/0.14 |  |
| 160+ | 24 | 0.013 | 0.06 | 0.037 | - | 0.11 | 0.05/0.06 |  |
| 80-99 | 24 | 0.338 | 0.28 | 0.309 | 0.23 | 0.38 | 0.26/0.28 |  |
| 60-79 | 24 | 0.195 | 0.31 | 0.253 | 0.18 | - | 0.31/0.32 |  |
| 140-159 | 24 | 0.041 | 0.04 | 0.041 | - | 0.12 | 0.04/0.05 |  |
| 120-139 | 24 | 0.123 | 0.08 | 0.102 | 0.03 | 0.18 | 0.07/0.08 |  |
| 100-119 | 24 | 0.262 | 0.18 | 0.221 | 0.15 | 0.30 | 0.17/0.18 |  |
