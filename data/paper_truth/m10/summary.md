# Truth Social weekly paper market-making - 10-minute version

_Updated 2026-12-18 03:50 UTC. Paper only: nothing is traded._

Rules: bid fair-7c / offer fair+7c on every range; fair = half model, half last trade; no quotes for 30 min after a post; reduce-only after 85% of the week; 5 per fill, 25 per range.

## Settled weeks

**0 weeks, 0 contracts, P&L $0.00**
Backtest expectation (43 weeks, 10-minute version): +4.9c per contract, about $9 a week, 67% of weeks profitable, ~57% round trips. Expect live results to come in lower.

| week | result | fills | contracts | round trips | P&L |
|---|---|---|---|---|---|

## Open positions (marked at current fair value)

| range | position | fair now |
|---|---|---|
| KXTRUTHSOCIAL-26DEC19-B109 | +22 | 0.0249 |
| KXTRUTHSOCIAL-26DEC19-B129 | +15 | 0.0066 |
| KXTRUTHSOCIAL-26DEC19-B69 | -20 | 0.2795 |
| KXTRUTHSOCIAL-26DEC19-B89 | +1 | 0.0794 |
| KXTRUTHSOCIAL-26DEC19-T60 | -25 | 0.6143 |

Open weeks marked to fair: $-16.00

## Health

- Feed: last good poll 0.0 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-14: feed 1, Kalshi 1; 2026-12-15: feed 0, Kalshi 0; 2026-12-16: feed 13, Kalshi 13)
- Posts in the last 30 min: 0
- Feed delay (2-minute poller): 26 posts: median 1.9 min, 90th pct 2.7 min, max 3.2 min
- Feed delay (10-minute poller): 26 posts: median 4.6 min, 90th pct 9.4 min, max 10.7 min
- Posts known to the model: 12010 (latest 2026-12-17 15:34:32.610000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 30 | 0.539 | 0.69 | 0.614 | 0.54 | - | 0.68/0.69 |  |
| 160+ | 30 | 0.000 | 0.01 | 0.005 | - | - | 0.01/0.02 | fair outside 3-97% |
| 80-99 | 30 | 0.099 | 0.06 | 0.079 | - | 0.15 | 0.06/0.07 |  |
| 60-79 | 30 | 0.339 | 0.22 | 0.280 | 0.20 | 0.35 | 0.22/0.23 |  |
| 140-159 | 30 | 0.001 | 0.01 | 0.005 | - | - | 0.01/0.02 | fair outside 3-97% |
| 120-139 | 30 | 0.003 | 0.01 | 0.007 | - | - | 0.01/0.02 | fair outside 3-97% |
| 100-119 | 30 | 0.020 | 0.03 | 0.025 | - | - | 0.03/0.04 | fair outside 3-97% |
