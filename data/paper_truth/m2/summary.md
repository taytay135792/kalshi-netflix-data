# Truth Social weekly paper market-making - 2-minute version

_Updated 2026-12-18 18:09 UTC. Paper only: nothing is traded._

Rules: bid fair-7c / offer fair+7c on every range; fair = half model, half last trade; no quotes for 30 min after a post; reduce-only after 85% of the week; 5 per fill, 25 per range.

## Settled weeks

**0 weeks, 0 contracts, P&L $0.00**
Backtest expectation (43 weeks, 10-minute version): +4.9c per contract, about $9 a week, 67% of weeks profitable, ~57% round trips. Expect live results to come in lower.

| week | result | fills | contracts | round trips | P&L |
|---|---|---|---|---|---|

## Open positions (marked at current fair value)

| range | position | fair now |
|---|---|---|
| KXTRUTHSOCIAL-26DEC19-B109 | +22 | 0.022 |
| KXTRUTHSOCIAL-26DEC19-B129 | +15 | 0.0059 |
| KXTRUTHSOCIAL-26DEC19-B69 | -20 | 0.3255 |
| KXTRUTHSOCIAL-26DEC19-T60 | -25 | 0.578 |

Open weeks marked to fair: $-15.50

## Health

- Feed: last good poll 0.1 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-15: feed 0, Kalshi 0; 2026-12-16: feed 13, Kalshi 13; 2026-12-17: feed 11, Kalshi 11)
- Posts in the last 30 min: 1
- Feed delay (2-minute poller): 34 posts: median 1.7 min, 90th pct 2.8 min, max 11.5 min
- Feed delay (10-minute poller): 34 posts: median 3.7 min, 90th pct 9.7 min, max 17.3 min
- Posts known to the model: 12018 (latest 2026-12-18 12:44:21.383000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 38 | 0.526 | 0.63 | 0.578 | - | - | 0.61/0.68 | 1 new post(s) in the last 30 min |
| 160+ | 38 | 0.000 | 0.01 | 0.005 | - | - | 0.01/0.02 | 1 new post(s) in the last 30 min |
| 80-99 | 38 | 0.087 | 0.05 | 0.069 | - | - | 0.05/0.06 | 1 new post(s) in the last 30 min |
| 60-79 | 38 | 0.371 | 0.28 | 0.326 | - | - | 0.22/0.33 | 1 new post(s) in the last 30 min |
| 140-159 | 38 | 0.000 | 0.01 | 0.005 | - | - | /0.01 | 1 new post(s) in the last 30 min |
| 120-139 | 38 | 0.002 | 0.01 | 0.006 | - | - | 0.01/0.02 | 1 new post(s) in the last 30 min |
| 100-119 | 38 | 0.014 | 0.03 | 0.022 | - | - | 0.03/0.04 | 1 new post(s) in the last 30 min |
