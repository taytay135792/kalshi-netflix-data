# Truth Social weekly paper market-making - 2-minute version

_Updated 2026-12-28 07:20 UTC. Paper only: nothing is traded._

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
| KXTRUTHSOCIAL-27JAN02-B109 | +6 | 0.2224 |
| KXTRUTHSOCIAL-27JAN02-B89 | +1 | 0.2494 |
| KXTRUTHSOCIAL-27JAN02-T60 | -13 | 0.0832 |

Open weeks marked to fair: $3.81

## Health

- Feed: last good poll 0.2 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-25: feed 10, Kalshi 10; 2026-12-26: feed 1, Kalshi 1; 2026-12-27: feed 7, Kalshi 7)
- Posts in the last 30 min: 11
- Feed delay (2-minute poller): 155 posts: median 1.8 min, 90th pct 2.8 min, max 11.5 min
- Feed delay (10-minute poller): 155 posts: median 6.1 min, 90th pct 10.4 min, max 18.3 min
- Posts known to the model: 12137 (latest 2026-12-28 02:08:03.888000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 21 | 0.026 | 0.14 | 0.083 | - | - | 0.15/0.22 | 11 new post(s) in the last 30 min |
| 160+ | 21 | 0.031 | 0.06 | 0.045 | - | - | 0.06/0.1 | 11 new post(s) in the last 30 min |
| 80-99 | 21 | 0.299 | 0.2 | 0.249 | - | - | 0.21/0.3 | 11 new post(s) in the last 30 min |
| 60-79 | 21 | 0.165 | 0.29 | 0.228 | - | - | 0.29/0.33 | 11 new post(s) in the last 30 min |
| 140-159 | 21 | 0.064 | 0.05 | 0.057 | - | - | 0.04/0.06 | 11 new post(s) in the last 30 min |
| 120-139 | 21 | 0.150 | 0.07 | 0.110 | - | - | 0.06/0.16 | 11 new post(s) in the last 30 min |
| 100-119 | 21 | 0.265 | 0.18 | 0.222 | - | - | 0.16/0.25 | 11 new post(s) in the last 30 min |
