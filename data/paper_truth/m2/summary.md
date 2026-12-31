# Truth Social weekly paper market-making - 2-minute version

_Updated 2026-12-31 18:48 UTC. Paper only: nothing is traded._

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
| KXTRUTHSOCIAL-27JAN02-B109 | +6 | 0.0734 |
| KXTRUTHSOCIAL-27JAN02-B69 | -25 | 0.4998 |
| KXTRUTHSOCIAL-27JAN02-B89 | +25 | 0.2413 |
| KXTRUTHSOCIAL-27JAN02-T60 | -25 | 0.1331 |

Open weeks marked to fair: $-2.20

## Health

- Feed: last good poll 0.2 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-28: feed 19, Kalshi 19; 2026-12-29: feed 12, Kalshi 12; 2026-12-30: feed 4, Kalshi 4)
- Posts in the last 30 min: 2
- Feed delay (2-minute poller): 179 posts: median 1.9 min, 90th pct 3.0 min, max 14.2 min
- Feed delay (10-minute poller): 177 posts: median 5.9 min, 90th pct 10.3 min, max 18.3 min
- Posts known to the model: 12161 (latest 2026-12-31 13:28:42.797000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 45 | 0.096 | 0.17 | 0.133 | - | - | 0.16/0.19 | 2 new post(s) in the last 30 min |
| 160+ | 45 | 0.000 | 0.03 | 0.015 | - | - | 0.01/0.03 | 2 new post(s) in the last 30 min |
| 80-99 | 45 | 0.302 | 0.18 | 0.241 | - | - | 0.15/0.17 | 2 new post(s) in the last 30 min |
| 60-79 | 45 | 0.509 | 0.49 | 0.500 | - | - | 0.52/0.55 | 2 new post(s) in the last 30 min |
| 140-159 | 45 | 0.002 | - | 0.002 | - | - | 0.01/0.03 | 2 new post(s) in the last 30 min |
| 120-139 | 45 | 0.013 | 0.02 | 0.017 | - | - | 0.01/0.04 | 2 new post(s) in the last 30 min |
| 100-119 | 45 | 0.077 | 0.07 | 0.073 | - | - | 0.08/0.09 | 2 new post(s) in the last 30 min |
