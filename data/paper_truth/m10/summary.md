# Truth Social weekly paper market-making - 10-minute version

_Updated 2026-12-18 15:51 UTC. Paper only: nothing is traded._

Rules: bid fair-7c / offer fair+7c on every range; fair = half model, half last trade; no quotes for 30 min after a post; reduce-only after 85% of the week; 5 per fill, 25 per range.

## Settled weeks

**0 weeks, 0 contracts, P&L $0.00**
Backtest expectation (43 weeks, 10-minute version): +4.9c per contract, about $9 a week, 67% of weeks profitable, ~57% round trips. Expect live results to come in lower.

| week | result | fills | contracts | round trips | P&L |
|---|---|---|---|---|---|

## Open positions (marked at current fair value)

| range | position | fair now |
|---|---|---|
| KXTRUTHSOCIAL-26DEC19-B109 | +22 | 0.0224 |
| KXTRUTHSOCIAL-26DEC19-B129 | +15 | 0.0062 |
| KXTRUTHSOCIAL-26DEC19-B69 | -20 | 0.2974 |
| KXTRUTHSOCIAL-26DEC19-B89 | +1 | 0.0654 |
| KXTRUTHSOCIAL-26DEC19-T60 | -25 | 0.6135 |

Open weeks marked to fair: $-16.42

## Health

- Feed: last good poll 0.0 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-15: feed 0, Kalshi 0; 2026-12-16: feed 13, Kalshi 13; 2026-12-17: feed 11, Kalshi 11)
- Posts in the last 30 min: 0
- Feed delay (2-minute poller): 31 posts: median 1.7 min, 90th pct 2.6 min, max 3.2 min
- Feed delay (10-minute poller): 31 posts: median 3.7 min, 90th pct 8.8 min, max 10.7 min
- Posts known to the model: 12015 (latest 2026-12-18 07:10:20.766000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 35 | 0.577 | 0.65 | 0.614 | 0.54 | - | 0.64/0.68 |  |
| 160+ | 35 | 0.000 | 0.01 | 0.005 | - | - | 0.01/0.02 | fair outside 3-97% |
| 80-99 | 35 | 0.081 | 0.05 | 0.065 | - | 0.14 | 0.05/0.06 |  |
| 60-79 | 35 | 0.325 | 0.27 | 0.297 | 0.22 | 0.37 | 0.21/0.27 |  |
| 140-159 | 35 | 0.000 | 0.01 | 0.005 | - | - | 0.01/0.02 | fair outside 3-97% |
| 120-139 | 35 | 0.002 | 0.01 | 0.006 | - | - | 0.01/0.02 | fair outside 3-97% |
| 100-119 | 35 | 0.015 | 0.03 | 0.022 | - | - | 0.03/0.04 | fair outside 3-97% |
