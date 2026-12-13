# Truth Social weekly paper market-making - 10-minute version

_Updated 2026-12-13 21:51 UTC. Paper only: nothing is traded._

Rules: bid fair-7c / offer fair+7c on every range; fair = half model, half last trade; no quotes for 30 min after a post; reduce-only after 85% of the week; 5 per fill, 25 per range.

## Settled weeks

**0 weeks, 0 contracts, P&L $0.00**
Backtest expectation (43 weeks, 10-minute version): +4.9c per contract, about $9 a week, 67% of weeks profitable, ~57% round trips. Expect live results to come in lower.

| week | result | fills | contracts | round trips | P&L |
|---|---|---|---|---|---|

## Open positions (marked at current fair value)

| range | position | fair now |
|---|---|---|
| KXTRUTHSOCIAL-26DEC19-B69 | -13 | 0.1685 |
| KXTRUTHSOCIAL-26DEC19-T60 | -16 | 0.1235 |

Open weeks marked to fair: $2.02

## Health

- Feed: last good poll 0.0 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-10: feed 11, Kalshi 11; 2026-12-11: feed 2, Kalshi 2; 2026-12-12: feed 13, Kalshi 13)
- Posts in the last 30 min: 0
- Feed delay (2-minute poller): no new posts seen yet
- Feed delay (10-minute poller): no new posts seen yet
- Posts known to the model: 11984 (latest 2026-12-13 14:43:35.024000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 4 | 0.027 | 0.22 | 0.123 | 0.05 | 0.20 | 0.19/0.23 |  |
| 160+ | 4 | 0.083 | 0.08 | 0.081 | 0.01 | 0.16 | 0.07/0.13 |  |
| 80-99 | 4 | 0.225 | 0.2 | 0.212 | 0.14 | 0.29 | 0.17/0.22 |  |
| 60-79 | 4 | 0.117 | 0.22 | 0.169 | 0.09 | 0.24 | 0.2/0.28 |  |
| 140-159 | 4 | 0.110 | 0.09 | 0.100 | 0.02 | 0.17 | 0.09/0.13 |  |
| 120-139 | 4 | 0.190 | - | 0.190 | 0.10 | 0.26 | 0.06/0.11 |  |
| 100-119 | 4 | 0.249 | - | 0.249 | 0.14 | 0.32 | 0.11/0.15 |  |
