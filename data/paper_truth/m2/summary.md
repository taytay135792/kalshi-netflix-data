# Truth Social weekly paper market-making - 2-minute version

_Updated 2026-12-31 14:28 UTC. Paper only: nothing is traded._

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
| KXTRUTHSOCIAL-27JAN02-B109 | +6 | 0.0775 |
| KXTRUTHSOCIAL-27JAN02-B69 | -25 | 0.4822 |
| KXTRUTHSOCIAL-27JAN02-B89 | +25 | 0.2953 |
| KXTRUTHSOCIAL-27JAN02-T60 | -25 | 0.1525 |

Open weeks marked to fair: $-0.87

## Health

- Feed: last good poll 0.2 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-28: feed 19, Kalshi 19; 2026-12-29: feed 12, Kalshi 12; 2026-12-30: feed 4, Kalshi 4)
- Posts in the last 30 min: 1
- Feed delay (2-minute poller): 177 posts: median 1.9 min, 90th pct 2.9 min, max 11.5 min
- Feed delay (10-minute poller): 177 posts: median 5.9 min, 90th pct 10.3 min, max 18.3 min
- Posts known to the model: 12159 (latest 2026-12-31 09:05:36.861000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 43 | 0.115 | 0.19 | 0.152 | - | - | 0.15/0.19 | 1 new post(s) in the last 30 min |
| 160+ | 43 | 0.001 | - | 0.001 | - | - | 0.03/0.04 | 1 new post(s) in the last 30 min |
| 80-99 | 43 | 0.295 | - | 0.295 | - | - | 0.2/0.21 | 1 new post(s) in the last 30 min |
| 60-79 | 43 | 0.484 | 0.48 | 0.482 | - | - | 0.5/0.57 | 1 new post(s) in the last 30 min |
| 140-159 | 43 | 0.003 | - | 0.003 | - | - | 0.01/0.03 | 1 new post(s) in the last 30 min |
| 120-139 | 43 | 0.017 | - | 0.017 | - | - | 0.03/0.04 | 1 new post(s) in the last 30 min |
| 100-119 | 43 | 0.085 | 0.07 | 0.077 | - | - | 0.06/0.07 | 1 new post(s) in the last 30 min |
