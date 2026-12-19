# Truth Social weekly paper market-making - 10-minute version, faster-adapting model (half-life 4 days)

_Updated 2026-12-19 23:44 UTC. Paper only: nothing is traded._

Rules: bid fair-7c / offer fair+7c on every range; fair = half model, half last trade; no quotes for 30 min after a post; reduce-only after 85% of the week; 5 per fill, 25 per range.

## Settled weeks

**0 weeks, 0 contracts, P&L $0.00**
Backtest expectation (43 weeks, 10-minute version): +4.9c per contract, about $9 a week, 67% of weeks profitable, ~57% round trips. Expect live results to come in lower.

| week | result | fills | contracts | round trips | P&L |
|---|---|---|---|---|---|

## Open positions (marked at current fair value)

| range | position | fair now |
|---|---|---|
| KXTRUTHSOCIAL-26DEC19-B69 | -25 | 0.1419 |
| KXTRUTHSOCIAL-26DEC19-B89 | -25 | 0.015 |
| KXTRUTHSOCIAL-26DEC19-T60 | +25 | 0.8931 |

Open weeks marked to fair: $22.90

## Health

- Feed: last good poll 0.1 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-16: feed 13, Kalshi 13; 2026-12-17: feed 11, Kalshi 11; 2026-12-18: feed 10, Kalshi 10)
- Posts in the last 30 min: 2
- Feed delay (2-minute poller): 48 posts: median 1.8 min, 90th pct 2.8 min, max 11.5 min
- Feed delay (10-minute poller): 48 posts: median 5.3 min, 90th pct 10.3 min, max 17.3 min
- Posts known to the model: 12032 (latest 2026-12-19 18:26:26.173000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 52 | 0.976 | 0.81 | 0.893 | - | - | 0.73/0.76 | 2 new post(s) in the last 30 min |
| 160+ | 52 | 0.000 | - | 0.000 | - | - | /0.01 | 2 new post(s) in the last 30 min |
| 80-99 | 52 | 0.000 | 0.03 | 0.015 | - | - | 0.01/0.03 | 2 new post(s) in the last 30 min |
| 60-79 | 52 | 0.024 | 0.26 | 0.142 | - | - | 0.25/0.26 | 2 new post(s) in the last 30 min |
| 140-159 | 52 | 0.000 | - | 0.000 | - | - | /0.01 | 2 new post(s) in the last 30 min |
| 120-139 | 52 | 0.000 | - | 0.000 | - | - | /0.01 | 2 new post(s) in the last 30 min |
| 100-119 | 52 | 0.000 | 0.01 | 0.005 | - | - | /0.03 | 2 new post(s) in the last 30 min |
