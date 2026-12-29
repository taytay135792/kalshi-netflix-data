# Truth Social weekly paper market-making - 2-minute version

_Updated 2026-12-29 19:23 UTC. Paper only: nothing is traded._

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
| KXTRUTHSOCIAL-27JAN02-B109 | +6 | 0.1889 |
| KXTRUTHSOCIAL-27JAN02-B69 | -25 | 0.3166 |
| KXTRUTHSOCIAL-27JAN02-B89 | +1 | 0.3156 |
| KXTRUTHSOCIAL-27JAN02-T60 | -25 | 0.0845 |

Open weeks marked to fair: $4.51

## Health

- Feed: last good poll 0.2 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-26: feed 1, Kalshi 1; 2026-12-27: feed 7, Kalshi 7; 2026-12-28: feed 19, Kalshi 19)
- Posts in the last 30 min: 0
- Feed delay (2-minute poller): 164 posts: median 1.8 min, 90th pct 2.8 min, max 11.5 min
- Feed delay (10-minute poller): 164 posts: median 6.0 min, 90th pct 10.4 min, max 18.3 min
- Posts known to the model: 12146 (latest 2026-12-29 09:27:30.528000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 30 | 0.049 | 0.12 | 0.085 | 0.01 | - | 0.11/0.12 |  |
| 160+ | 30 | 0.005 | 0.05 | 0.028 | - | - | 0.05/0.06 | fair outside 3-97% |
| 80-99 | 30 | 0.361 | 0.27 | 0.316 | 0.24 | 0.39 | 0.26/0.27 |  |
| 60-79 | 30 | 0.283 | 0.35 | 0.317 | 0.24 | - | 0.33/0.34 |  |
| 140-159 | 30 | 0.019 | 0.04 | 0.030 | - | - | 0.04/0.05 | fair outside 3-97% |
| 120-139 | 30 | 0.074 | 0.07 | 0.072 | - | 0.15 | 0.07/0.08 |  |
| 100-119 | 30 | 0.208 | 0.17 | 0.189 | 0.11 | 0.26 | 0.16/0.17 |  |
