# Truth Social weekly paper market-making - 10-minute version, faster-adapting model (half-life 4 days)

_Updated 2026-12-18 17:01 UTC. Paper only: nothing is traded._

Rules: bid fair-7c / offer fair+7c on every range; fair = half model, half last trade; no quotes for 30 min after a post; reduce-only after 85% of the week; 5 per fill, 25 per range.

## Settled weeks

**0 weeks, 0 contracts, P&L $0.00**
Backtest expectation (43 weeks, 10-minute version): +4.9c per contract, about $9 a week, 67% of weeks profitable, ~57% round trips. Expect live results to come in lower.

| week | result | fills | contracts | round trips | P&L |
|---|---|---|---|---|---|

## Open positions (marked at current fair value)

| range | position | fair now |
|---|---|---|
| KXTRUTHSOCIAL-26DEC19-B69 | -25 | 0.2165 |
| KXTRUTHSOCIAL-26DEC19-B89 | -25 | 0.0301 |
| KXTRUTHSOCIAL-26DEC19-T60 | +25 | 0.7282 |

Open weeks marked to fair: $16.54

## Health

- Feed: last good poll 0.1 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-15: feed 0, Kalshi 0; 2026-12-16: feed 13, Kalshi 13; 2026-12-17: feed 11, Kalshi 11)
- Posts in the last 30 min: 1
- Feed delay (2-minute poller): 33 posts: median 1.6 min, 90th pct 2.6 min, max 3.2 min
- Feed delay (10-minute poller): 33 posts: median 3.7 min, 90th pct 8.7 min, max 10.7 min
- Posts known to the model: 12017 (latest 2026-12-18 11:34:16.447000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 37 | 0.826 | 0.63 | 0.728 | - | - | 0.61/0.68 | 1 new post(s) in the last 30 min |
| 160+ | 37 | 0.000 | 0.01 | 0.005 | - | - | 0.01/0.02 | 1 new post(s) in the last 30 min |
| 80-99 | 37 | 0.010 | 0.05 | 0.030 | - | - | 0.05/0.06 | 1 new post(s) in the last 30 min |
| 60-79 | 37 | 0.163 | 0.27 | 0.216 | - | - | 0.24/0.28 | 1 new post(s) in the last 30 min |
| 140-159 | 37 | 0.000 | 0.01 | 0.005 | - | - | /0.01 | 1 new post(s) in the last 30 min |
| 120-139 | 37 | 0.000 | 0.01 | 0.005 | - | - | 0.01/0.02 | 1 new post(s) in the last 30 min |
| 100-119 | 37 | 0.000 | 0.03 | 0.015 | - | - | 0.03/0.04 | 1 new post(s) in the last 30 min |
