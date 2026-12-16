# Truth Social weekly paper market-making - 10-minute version

_Updated 2026-12-16 21:57 UTC. Paper only: nothing is traded._

Rules: bid fair-7c / offer fair+7c on every range; fair = half model, half last trade; no quotes for 30 min after a post; reduce-only after 85% of the week; 5 per fill, 25 per range.

## Settled weeks

**0 weeks, 0 contracts, P&L $0.00**
Backtest expectation (43 weeks, 10-minute version): +4.9c per contract, about $9 a week, 67% of weeks profitable, ~57% round trips. Expect live results to come in lower.

| week | result | fills | contracts | round trips | P&L |
|---|---|---|---|---|---|

## Open positions (marked at current fair value)

| range | position | fair now |
|---|---|---|
| KXTRUTHSOCIAL-26DEC19-B109 | +22 | 0.0406 |
| KXTRUTHSOCIAL-26DEC19-B129 | +15 | 0.0095 |
| KXTRUTHSOCIAL-26DEC19-B69 | -25 | 0.2629 |
| KXTRUTHSOCIAL-26DEC19-B89 | +1 | 0.1153 |
| KXTRUTHSOCIAL-26DEC19-T60 | -25 | 0.5453 |

Open weeks marked to fair: $-13.16

## Health

- Feed: last good poll 0.0 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-13: feed 5, Kalshi 5; 2026-12-14: feed 1, Kalshi 1; 2026-12-15: feed 0, Kalshi 0)
- Posts in the last 30 min: 0
- Feed delay (2-minute poller): 9 posts: median 1.8 min, 90th pct 2.6 min, max 2.9 min
- Feed delay (10-minute poller): 9 posts: median 3.5 min, 90th pct 9.1 min, max 10.5 min
- Posts known to the model: 11993 (latest 2026-12-16 13:43:16.211000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 13 | 0.481 | 0.61 | 0.545 | 0.47 | - | 0.62/0.65 |  |
| 160+ | 13 | 0.000 | 0.02 | 0.010 | - | - | 0.01/0.02 | fair outside 3-97% |
| 80-99 | 13 | 0.141 | 0.09 | 0.115 | 0.04 | 0.19 | 0.09/0.1 |  |
| 60-79 | 13 | 0.326 | 0.2 | 0.263 | 0.19 | - | 0.19/0.22 |  |
| 140-159 | 13 | 0.002 | - | 0.002 | - | - | 0.01/0.02 | fair outside 3-97% |
| 120-139 | 13 | 0.009 | - | 0.009 | - | - | 0.01/0.02 | fair outside 3-97% |
| 100-119 | 13 | 0.041 | 0.04 | 0.041 | - | 0.12 | 0.03/0.04 |  |
