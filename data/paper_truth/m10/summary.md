# Truth Social weekly paper market-making - 10-minute version

_Updated 2026-12-19 22:14 UTC. Paper only: nothing is traded._

Rules: bid fair-7c / offer fair+7c on every range; fair = half model, half last trade; no quotes for 30 min after a post; reduce-only after 85% of the week; 5 per fill, 25 per range.

## Settled weeks

**0 weeks, 0 contracts, P&L $0.00**
Backtest expectation (43 weeks, 10-minute version): +4.9c per contract, about $9 a week, 67% of weeks profitable, ~57% round trips. Expect live results to come in lower.

| week | result | fills | contracts | round trips | P&L |
|---|---|---|---|---|---|

## Open positions (marked at current fair value)

| range | position | fair now |
|---|---|---|
| KXTRUTHSOCIAL-26DEC19-B109 | +22 | 0.005 |
| KXTRUTHSOCIAL-26DEC19-B129 | +15 | 0.0 |
| KXTRUTHSOCIAL-26DEC19-B69 | +7 | 0.0662 |
| KXTRUTHSOCIAL-26DEC19-B89 | +1 | 0.0052 |
| KXTRUTHSOCIAL-26DEC19-T60 | -15 | 0.9286 |

Open weeks marked to fair: $-22.75

## Health

- Feed: last good poll 0.0 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-16: feed 13, Kalshi 13; 2026-12-17: feed 11, Kalshi 11; 2026-12-18: feed 10, Kalshi 10)
- Posts in the last 30 min: 0
- Feed delay (2-minute poller): 43 posts: median 1.9 min, 90th pct 2.9 min, max 11.5 min
- Feed delay (10-minute poller): 43 posts: median 4.0 min, 90th pct 10.4 min, max 17.3 min
- Posts known to the model: 12027 (latest 2026-12-19 15:55:03.814000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 47 | 0.947 | 0.91 | 0.929 | 0.85 | - | 0.87/0.92 |  |
| 160+ | 47 | 0.000 | - | 0.000 | - | - | /0.01 | fair outside 3-97% |
| 80-99 | 47 | 0.000 | 0.01 | 0.005 | - | - | 0.01/0.02 | fair outside 3-97% |
| 60-79 | 47 | 0.052 | 0.08 | 0.066 | - | 0.14 | 0.07/0.1 |  |
| 140-159 | 47 | 0.000 | - | 0.000 | - | - | /0.01 | fair outside 3-97% |
| 120-139 | 47 | 0.000 | - | 0.000 | - | - | /0.01 | fair outside 3-97% |
| 100-119 | 47 | 0.000 | 0.01 | 0.005 | - | - | /0.03 | fair outside 3-97% |
