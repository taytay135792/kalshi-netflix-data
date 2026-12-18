# Truth Social weekly paper market-making - 10-minute version

_Updated 2026-12-18 18:51 UTC. Paper only: nothing is traded._

Rules: bid fair-7c / offer fair+7c on every range; fair = half model, half last trade; no quotes for 30 min after a post; reduce-only after 85% of the week; 5 per fill, 25 per range.

## Settled weeks

**0 weeks, 0 contracts, P&L $0.00**
Backtest expectation (43 weeks, 10-minute version): +4.9c per contract, about $9 a week, 67% of weeks profitable, ~57% round trips. Expect live results to come in lower.

| week | result | fills | contracts | round trips | P&L |
|---|---|---|---|---|---|

## Open positions (marked at current fair value)

| range | position | fair now |
|---|---|---|
| KXTRUTHSOCIAL-26DEC19-B109 | +22 | 0.0281 |
| KXTRUTHSOCIAL-26DEC19-B129 | +15 | 0.0021 |
| KXTRUTHSOCIAL-26DEC19-B69 | -20 | 0.3767 |
| KXTRUTHSOCIAL-26DEC19-B89 | +1 | 0.0903 |
| KXTRUTHSOCIAL-26DEC19-T60 | -25 | 0.5136 |

Open weeks marked to fair: $-15.44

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
| <60 | 40 | 0.467 | 0.56 | 0.514 | 0.44 | - | 0.56/0.65 |  |
| 160+ | 40 | 0.000 | 0.01 | 0.005 | - | - | 0.01/0.02 | fair outside 3-97% |
| 80-99 | 40 | 0.101 | 0.08 | 0.090 | 0.02 | 0.17 | 0.05/0.07 |  |
| 60-79 | 40 | 0.413 | 0.34 | 0.377 | 0.30 | 0.45 | 0.27/0.35 |  |
| 140-159 | 40 | 0.000 | 0.01 | 0.005 | - | - | /0.01 | fair outside 3-97% |
| 120-139 | 40 | 0.002 | - | 0.002 | - | - | 0.01/0.02 | fair outside 3-97% |
| 100-119 | 40 | 0.016 | 0.04 | 0.028 | - | - | 0.04/0.05 | fair outside 3-97% |
