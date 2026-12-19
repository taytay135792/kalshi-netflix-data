# Truth Social weekly paper market-making - 10-minute version

_Updated 2026-12-19 12:23 UTC. Paper only: nothing is traded._

Rules: bid fair-7c / offer fair+7c on every range; fair = half model, half last trade; no quotes for 30 min after a post; reduce-only after 85% of the week; 5 per fill, 25 per range.

## Settled weeks

**0 weeks, 0 contracts, P&L $0.00**
Backtest expectation (43 weeks, 10-minute version): +4.9c per contract, about $9 a week, 67% of weeks profitable, ~57% round trips. Expect live results to come in lower.

| week | result | fills | contracts | round trips | P&L |
|---|---|---|---|---|---|

## Open positions (marked at current fair value)

| range | position | fair now |
|---|---|---|
| KXTRUTHSOCIAL-26DEC19-B109 | +22 | 0.0076 |
| KXTRUTHSOCIAL-26DEC19-B129 | +15 | 0.0016 |
| KXTRUTHSOCIAL-26DEC19-B69 | +7 | 0.1802 |
| KXTRUTHSOCIAL-26DEC19-B89 | +1 | 0.0372 |
| KXTRUTHSOCIAL-26DEC19-T60 | -25 | 0.7865 |

Open weeks marked to fair: $-19.16

## Health

- Feed: last good poll 0.1 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-16: feed 13, Kalshi 13; 2026-12-17: feed 11, Kalshi 11; 2026-12-18: feed 10, Kalshi 10)
- Posts in the last 30 min: 1
- Feed delay (2-minute poller): 37 posts: median 1.7 min, 90th pct 2.7 min, max 11.5 min
- Feed delay (10-minute poller): 37 posts: median 3.5 min, 90th pct 9.3 min, max 17.3 min
- Posts known to the model: 12021 (latest 2026-12-19 07:10:03.615000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 41 | 0.773 | 0.8 | 0.786 | - | - | 0.74/0.8 | 1 new post(s) in the last 30 min |
| 160+ | 41 | 0.000 | - | 0.000 | - | - | /0.01 | 1 new post(s) in the last 30 min |
| 80-99 | 41 | 0.037 | - | 0.037 | - | - | 0.03/0.06 | 1 new post(s) in the last 30 min |
| 60-79 | 41 | 0.180 | - | 0.180 | - | - | 0.15/0.21 | 1 new post(s) in the last 30 min |
| 140-159 | 41 | 0.000 | - | 0.000 | - | - | /0.01 | 1 new post(s) in the last 30 min |
| 120-139 | 41 | 0.002 | - | 0.002 | - | - | 0.01/0.02 | 1 new post(s) in the last 30 min |
| 100-119 | 41 | 0.008 | - | 0.008 | - | - | 0.02/0.03 | 1 new post(s) in the last 30 min |
