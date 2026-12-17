# Truth Social weekly paper market-making - 10-minute version

_Updated 2026-12-17 12:08 UTC. Paper only: nothing is traded._

Rules: bid fair-7c / offer fair+7c on every range; fair = half model, half last trade; no quotes for 30 min after a post; reduce-only after 85% of the week; 5 per fill, 25 per range.

## Settled weeks

**0 weeks, 0 contracts, P&L $0.00**
Backtest expectation (43 weeks, 10-minute version): +4.9c per contract, about $9 a week, 67% of weeks profitable, ~57% round trips. Expect live results to come in lower.

| week | result | fills | contracts | round trips | P&L |
|---|---|---|---|---|---|

## Open positions (marked at current fair value)

| range | position | fair now |
|---|---|---|
| KXTRUTHSOCIAL-26DEC19-B109 | +22 | 0.0355 |
| KXTRUTHSOCIAL-26DEC19-B129 | +15 | 0.0106 |
| KXTRUTHSOCIAL-26DEC19-B69 | -20 | 0.2566 |
| KXTRUTHSOCIAL-26DEC19-B89 | +1 | 0.1042 |
| KXTRUTHSOCIAL-26DEC19-T60 | -25 | 0.5812 |

Open weeks marked to fair: $-13.81

## Health

- Feed: last good poll 0.1 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-14: feed 1, Kalshi 1; 2026-12-15: feed 0, Kalshi 0; 2026-12-16: feed 13, Kalshi 13)
- Posts in the last 30 min: 0
- Feed delay (2-minute poller): 15 posts: median 1.8 min, 90th pct 2.9 min, max 3.2 min
- Feed delay (10-minute poller): 15 posts: median 3.5 min, 90th pct 9.8 min, max 10.7 min
- Posts known to the model: 11999 (latest 2026-12-16 18:49:13.326000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 19 | 0.512 | 0.65 | 0.581 | 0.51 | - | 0.66/0.68 |  |
| 160+ | 19 | 0.001 | 0.01 | 0.005 | - | - | 0.01/0.02 | fair outside 3-97% |
| 80-99 | 19 | 0.128 | 0.08 | 0.104 | 0.03 | 0.18 | 0.08/0.09 |  |
| 60-79 | 19 | 0.303 | 0.21 | 0.257 | 0.18 | 0.33 | 0.21/0.22 |  |
| 140-159 | 19 | 0.003 | 0.01 | 0.006 | - | - | 0.01/0.02 | fair outside 3-97% |
| 120-139 | 19 | 0.011 | 0.01 | 0.011 | - | - | 0.01/0.02 | fair outside 3-97% |
| 100-119 | 19 | 0.041 | 0.03 | 0.035 | - | 0.11 | 0.03/0.04 |  |
