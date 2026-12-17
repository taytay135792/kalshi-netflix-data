# Truth Social weekly paper market-making - 10-minute version

_Updated 2026-12-17 12:18 UTC. Paper only: nothing is traded._

Rules: bid fair-7c / offer fair+7c on every range; fair = half model, half last trade; no quotes for 30 min after a post; reduce-only after 85% of the week; 5 per fill, 25 per range.

## Settled weeks

**0 weeks, 0 contracts, P&L $0.00**
Backtest expectation (43 weeks, 10-minute version): +4.9c per contract, about $9 a week, 67% of weeks profitable, ~57% round trips. Expect live results to come in lower.

| week | result | fills | contracts | round trips | P&L |
|---|---|---|---|---|---|

## Open positions (marked at current fair value)

| range | position | fair now |
|---|---|---|
| KXTRUTHSOCIAL-26DEC19-B109 | +22 | 0.0523 |
| KXTRUTHSOCIAL-26DEC19-B129 | +15 | 0.0194 |
| KXTRUTHSOCIAL-26DEC19-B69 | -20 | 0.3011 |
| KXTRUTHSOCIAL-26DEC19-B89 | +1 | 0.1765 |
| KXTRUTHSOCIAL-26DEC19-T60 | -11 | 0.4025 |

Open weeks marked to fair: $-11.22

## Health

- Feed: last good poll 0.0 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-14: feed 1, Kalshi 1; 2026-12-15: feed 0, Kalshi 0; 2026-12-16: feed 13, Kalshi 13)
- Posts in the last 30 min: 6
- Feed delay (2-minute poller): 21 posts: median 1.9 min, 90th pct 2.8 min, max 3.2 min
- Feed delay (10-minute poller): 21 posts: median 4.0 min, 90th pct 8.8 min, max 10.7 min
- Posts known to the model: 12005 (latest 2026-12-17 07:15:02.692000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 25 | 0.365 | 0.44 | 0.403 | - | - | 0.43/0.45 | 6 new post(s) in the last 30 min |
| 160+ | 25 | 0.002 | 0.01 | 0.006 | - | - | 0.01/0.02 | 6 new post(s) in the last 30 min |
| 80-99 | 25 | 0.183 | 0.17 | 0.176 | - | - | 0.16/0.18 | 6 new post(s) in the last 30 min |
| 60-79 | 25 | 0.362 | 0.24 | 0.301 | - | - | 0.23/0.24 | 6 new post(s) in the last 30 min |
| 140-159 | 25 | 0.005 | 0.01 | 0.007 | - | - | 0.01/0.02 | 6 new post(s) in the last 30 min |
| 120-139 | 25 | 0.019 | 0.02 | 0.019 | - | - | 0.01/0.02 | 6 new post(s) in the last 30 min |
| 100-119 | 25 | 0.065 | 0.04 | 0.052 | - | - | 0.04/0.08 | 6 new post(s) in the last 30 min |
