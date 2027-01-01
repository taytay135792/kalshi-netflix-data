# Truth Social weekly paper market-making - 2-minute version

_Updated 2027-01-01 02:49 UTC. Paper only: nothing is traded._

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
| KXTRUTHSOCIAL-27JAN02-B109 | +6 | 0.0612 |
| KXTRUTHSOCIAL-27JAN02-B69 | -25 | 0.5831 |
| KXTRUTHSOCIAL-27JAN02-B89 | +25 | 0.2275 |
| KXTRUTHSOCIAL-27JAN02-T60 | -25 | 0.124 |

Open weeks marked to fair: $-4.47

## Health

- Feed: last good poll 0.1 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-28: feed 19, Kalshi 19; 2026-12-29: feed 12, Kalshi 12; 2026-12-30: feed 4, Kalshi 4)
- Posts in the last 30 min: 1
- Feed delay (2-minute poller): 184 posts: median 1.9 min, 90th pct 3.2 min, max 15.1 min
- Feed delay (10-minute poller): 183 posts: median 6.1 min, 90th pct 10.5 min, max 22.1 min
- Posts known to the model: 12166 (latest 2026-12-31 21:35:04.364000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 50 | 0.068 | 0.18 | 0.124 | - | - | 0.12/0.13 | 1 new post(s) in the last 30 min |
| 160+ | 50 | 0.000 | - | 0.000 | - | - | 0.01/0.02 | 1 new post(s) in the last 30 min |
| 80-99 | 50 | 0.295 | 0.16 | 0.228 | - | - | 0.16/0.18 | 1 new post(s) in the last 30 min |
| 60-79 | 50 | 0.566 | 0.6 | 0.583 | - | - | 0.6/0.62 | 1 new post(s) in the last 30 min |
| 140-159 | 50 | 0.001 | - | 0.001 | - | - | 0.01/0.02 | 1 new post(s) in the last 30 min |
| 120-139 | 50 | 0.009 | - | 0.009 | - | - | 0.01/0.02 | 1 new post(s) in the last 30 min |
| 100-119 | 50 | 0.061 | - | 0.061 | - | - | 0.05/0.08 | 1 new post(s) in the last 30 min |
