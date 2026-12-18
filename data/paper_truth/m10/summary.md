# Truth Social weekly paper market-making - 10-minute version

_Updated 2026-12-18 22:41 UTC. Paper only: nothing is traded._

Rules: bid fair-7c / offer fair+7c on every range; fair = half model, half last trade; no quotes for 30 min after a post; reduce-only after 85% of the week; 5 per fill, 25 per range.

## Settled weeks

**0 weeks, 0 contracts, P&L $0.00**
Backtest expectation (43 weeks, 10-minute version): +4.9c per contract, about $9 a week, 67% of weeks profitable, ~57% round trips. Expect live results to come in lower.

| week | result | fills | contracts | round trips | P&L |
|---|---|---|---|---|---|

## Open positions (marked at current fair value)

| range | position | fair now |
|---|---|---|
| KXTRUTHSOCIAL-26DEC19-B109 | +22 | 0.0234 |
| KXTRUTHSOCIAL-26DEC19-B129 | +15 | 0.0054 |
| KXTRUTHSOCIAL-26DEC19-B69 | -20 | 0.3432 |
| KXTRUTHSOCIAL-26DEC19-B89 | +1 | 0.0627 |
| KXTRUTHSOCIAL-26DEC19-T60 | -25 | 0.6104 |

Open weeks marked to fair: $-17.26

## Health

- Feed: last good poll 0.0 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-15: feed 0, Kalshi 0; 2026-12-16: feed 13, Kalshi 13; 2026-12-17: feed 11, Kalshi 11)
- Posts in the last 30 min: 0
- Feed delay (2-minute poller): 36 posts: median 1.7 min, 90th pct 2.7 min, max 11.5 min
- Feed delay (10-minute poller): 36 posts: median 3.6 min, 90th pct 9.4 min, max 17.3 min
- Posts known to the model: 12020 (latest 2026-12-18 13:09:48.985000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 40 | 0.601 | 0.62 | 0.610 | 0.54 | - | 0.53/0.66 |  |
| 160+ | 40 | 0.000 | 0.01 | 0.005 | - | - | /0.01 | fair outside 3-97% |
| 80-99 | 40 | 0.055 | 0.07 | 0.063 | - | 0.14 | 0.05/0.08 |  |
| 60-79 | 40 | 0.336 | 0.35 | 0.343 | 0.27 | 0.42 | 0.23/0.35 |  |
| 140-159 | 40 | 0.000 | - | 0.000 | - | - | /0.02 | fair outside 3-97% |
| 120-139 | 40 | 0.001 | 0.01 | 0.005 | - | - | 0.01/0.02 | fair outside 3-97% |
| 100-119 | 40 | 0.007 | 0.04 | 0.023 | - | - | 0.03/0.05 | fair outside 3-97% |
