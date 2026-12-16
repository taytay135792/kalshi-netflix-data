# Truth Social weekly paper market-making - 10-minute version

_Updated 2026-12-16 23:47 UTC. Paper only: nothing is traded._

Rules: bid fair-7c / offer fair+7c on every range; fair = half model, half last trade; no quotes for 30 min after a post; reduce-only after 85% of the week; 5 per fill, 25 per range.

## Settled weeks

**0 weeks, 0 contracts, P&L $0.00**
Backtest expectation (43 weeks, 10-minute version): +4.9c per contract, about $9 a week, 67% of weeks profitable, ~57% round trips. Expect live results to come in lower.

| week | result | fills | contracts | round trips | P&L |
|---|---|---|---|---|---|

## Open positions (marked at current fair value)

| range | position | fair now |
|---|---|---|
| KXTRUTHSOCIAL-26DEC19-B109 | +22 | 0.0433 |
| KXTRUTHSOCIAL-26DEC19-B129 | +15 | 0.0108 |
| KXTRUTHSOCIAL-26DEC19-B69 | -25 | 0.285 |
| KXTRUTHSOCIAL-26DEC19-B89 | +1 | 0.1233 |
| KXTRUTHSOCIAL-26DEC19-T60 | -25 | 0.5117 |

Open weeks marked to fair: $-12.79

## Health

- Feed: last good poll 0.0 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-13: feed 5, Kalshi 5; 2026-12-14: feed 1, Kalshi 1; 2026-12-15: feed 0, Kalshi 0)
- Posts in the last 30 min: 3
- Feed delay (2-minute poller): 12 posts: median 1.7 min, 90th pct 2.9 min, max 3.2 min
- Feed delay (10-minute poller): 13 posts: median 3.1 min, 90th pct 8.5 min, max 10.5 min
- Posts known to the model: 11997 (latest 2026-12-16 18:46:02.968000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 17 | 0.433 | 0.59 | 0.512 | - | - | 0.54/0.61 | 3 new post(s) in the last 30 min |
| 160+ | 17 | 0.000 | - | 0.000 | - | - | 0.01/0.02 | 3 new post(s) in the last 30 min |
| 80-99 | 17 | 0.157 | 0.09 | 0.123 | - | - | 0.09/0.1 | 3 new post(s) in the last 30 min |
| 60-79 | 17 | 0.350 | 0.22 | 0.285 | - | - | 0.2/0.23 | 3 new post(s) in the last 30 min |
| 140-159 | 17 | 0.002 | - | 0.002 | - | - | 0.01/0.02 | 3 new post(s) in the last 30 min |
| 120-139 | 17 | 0.011 | - | 0.011 | - | - | 0.01/0.02 | 3 new post(s) in the last 30 min |
| 100-119 | 17 | 0.047 | 0.04 | 0.043 | - | - | 0.03/0.04 | 3 new post(s) in the last 30 min |
