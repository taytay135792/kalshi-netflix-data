# Truth Social weekly paper market-making - 10-minute version

_Updated 2026-12-19 17:33 UTC. Paper only: nothing is traded._

Rules: bid fair-7c / offer fair+7c on every range; fair = half model, half last trade; no quotes for 30 min after a post; reduce-only after 85% of the week; 5 per fill, 25 per range.

## Settled weeks

**0 weeks, 0 contracts, P&L $0.00**
Backtest expectation (43 weeks, 10-minute version): +4.9c per contract, about $9 a week, 67% of weeks profitable, ~57% round trips. Expect live results to come in lower.

| week | result | fills | contracts | round trips | P&L |
|---|---|---|---|---|---|

## Open positions (marked at current fair value)

| range | position | fair now |
|---|---|---|
| KXTRUTHSOCIAL-26DEC19-B109 | +22 | 0.0053 |
| KXTRUTHSOCIAL-26DEC19-B129 | +15 | 0.005 |
| KXTRUTHSOCIAL-26DEC19-B69 | +7 | 0.1101 |
| KXTRUTHSOCIAL-26DEC19-B89 | +1 | 0.0088 |
| KXTRUTHSOCIAL-26DEC19-T60 | -25 | 0.8557 |

Open weeks marked to fair: $-21.39

## Health

- Feed: last good poll 0.0 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-16: feed 13, Kalshi 13; 2026-12-17: feed 11, Kalshi 11; 2026-12-18: feed 10, Kalshi 10)
- Posts in the last 30 min: 0
- Feed delay (2-minute poller): 37 posts: median 1.7 min, 90th pct 2.7 min, max 11.5 min
- Feed delay (10-minute poller): 37 posts: median 3.5 min, 90th pct 9.3 min, max 17.3 min
- Posts known to the model: 12021 (latest 2026-12-19 07:10:03.615000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 41 | 0.901 | 0.81 | 0.856 | 0.78 | - | 0.82/0.85 |  |
| 160+ | 41 | 0.000 | 0.01 | 0.005 | - | - | /0.01 | fair outside 3-97% |
| 80-99 | 41 | 0.008 | 0.01 | 0.009 | - | - | 0.01/0.03 | fair outside 3-97% |
| 60-79 | 41 | 0.090 | 0.13 | 0.110 | - | 0.19 | 0.12/0.16 |  |
| 140-159 | 41 | 0.000 | - | 0.000 | - | - | /0.01 | fair outside 3-97% |
| 120-139 | 41 | 0.000 | 0.01 | 0.005 | - | - | 0.01/0.02 | fair outside 3-97% |
| 100-119 | 41 | 0.001 | 0.01 | 0.005 | - | - | 0.01/0.02 | fair outside 3-97% |
