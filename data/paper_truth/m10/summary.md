# Truth Social weekly paper market-making - 10-minute version

_Updated 2026-12-18 14:21 UTC. Paper only: nothing is traded._

Rules: bid fair-7c / offer fair+7c on every range; fair = half model, half last trade; no quotes for 30 min after a post; reduce-only after 85% of the week; 5 per fill, 25 per range.

## Settled weeks

**0 weeks, 0 contracts, P&L $0.00**
Backtest expectation (43 weeks, 10-minute version): +4.9c per contract, about $9 a week, 67% of weeks profitable, ~57% round trips. Expect live results to come in lower.

| week | result | fills | contracts | round trips | P&L |
|---|---|---|---|---|---|

## Open positions (marked at current fair value)

| range | position | fair now |
|---|---|---|
| KXTRUTHSOCIAL-26DEC19-B109 | +22 | 0.0294 |
| KXTRUTHSOCIAL-26DEC19-B129 | +15 | 0.0117 |
| KXTRUTHSOCIAL-26DEC19-B69 | -20 | 0.3028 |
| KXTRUTHSOCIAL-26DEC19-B89 | +1 | 0.0762 |
| KXTRUTHSOCIAL-26DEC19-T60 | -25 | 0.5945 |

Open weeks marked to fair: $-15.81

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
| <60 | 35 | 0.549 | 0.64 | 0.595 | 0.52 | - | 0.62/0.68 |  |
| 160+ | 35 | 0.000 | 0.02 | 0.010 | - | - | 0.01/0.02 | fair outside 3-97% |
| 80-99 | 35 | 0.092 | 0.06 | 0.076 | - | 0.15 | 0.05/0.07 |  |
| 60-79 | 35 | 0.336 | 0.27 | 0.303 | 0.23 | 0.38 | 0.23/0.27 |  |
| 140-159 | 35 | 0.001 | 0.02 | 0.010 | - | - | 0.01/0.02 | fair outside 3-97% |
| 120-139 | 35 | 0.003 | 0.02 | 0.012 | - | - | 0.01/0.02 | fair outside 3-97% |
| 100-119 | 35 | 0.019 | 0.04 | 0.029 | - | - | 0.03/0.04 | fair outside 3-97% |
