# Truth Social weekly paper market-making - 10-minute version

_Updated 2026-12-18 12:11 UTC. Paper only: nothing is traded._

Rules: bid fair-7c / offer fair+7c on every range; fair = half model, half last trade; no quotes for 30 min after a post; reduce-only after 85% of the week; 5 per fill, 25 per range.

## Settled weeks

**0 weeks, 0 contracts, P&L $0.00**
Backtest expectation (43 weeks, 10-minute version): +4.9c per contract, about $9 a week, 67% of weeks profitable, ~57% round trips. Expect live results to come in lower.

| week | result | fills | contracts | round trips | P&L |
|---|---|---|---|---|---|

## Open positions (marked at current fair value)

| range | position | fair now |
|---|---|---|
| KXTRUTHSOCIAL-26DEC19-B109 | +22 | 0.037 |
| KXTRUTHSOCIAL-26DEC19-B129 | +15 | 0.0084 |
| KXTRUTHSOCIAL-26DEC19-B69 | -20 | 0.2717 |
| KXTRUTHSOCIAL-26DEC19-B89 | +1 | 0.0871 |
| KXTRUTHSOCIAL-26DEC19-T60 | -25 | 0.5337 |

Open weeks marked to fair: $-13.53

## Health

- Feed: last good poll 0.1 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-15: feed 0, Kalshi 0; 2026-12-16: feed 13, Kalshi 13; 2026-12-17: feed 11, Kalshi 11)
- Posts in the last 30 min: 5
- Feed delay (2-minute poller): 31 posts: median 1.7 min, 90th pct 2.6 min, max 3.2 min
- Feed delay (10-minute poller): 31 posts: median 3.7 min, 90th pct 8.8 min, max 10.7 min
- Posts known to the model: 12015 (latest 2026-12-18 07:10:20.766000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 35 | 0.477 | 0.59 | 0.534 | - | - | 0.55/0.6 | 5 new post(s) in the last 30 min |
| 160+ | 35 | 0.001 | - | 0.001 | - | - | 0.01/0.02 | 5 new post(s) in the last 30 min |
| 80-99 | 35 | 0.124 | 0.05 | 0.087 | - | - | 0.04/0.05 | 5 new post(s) in the last 30 min |
| 60-79 | 35 | 0.353 | 0.19 | 0.272 | - | - | 0.23/0.24 | 5 new post(s) in the last 30 min |
| 140-159 | 35 | 0.002 | - | 0.002 | - | - | 0.01/0.02 | 5 new post(s) in the last 30 min |
| 120-139 | 35 | 0.008 | - | 0.008 | - | - | 0.01/0.02 | 5 new post(s) in the last 30 min |
| 100-119 | 35 | 0.034 | 0.04 | 0.037 | - | - | 0.03/0.04 | 5 new post(s) in the last 30 min |
