# Truth Social weekly paper market-making - 2-minute version

_Updated 2026-12-13 23:19 UTC. Paper only: nothing is traded._

Rules: bid fair-7c / offer fair+7c on every range; fair = half model, half last trade; no quotes for 30 min after a post; reduce-only after 85% of the week; 5 per fill, 25 per range.

## Settled weeks

**0 weeks, 0 contracts, P&L $0.00**
Backtest expectation (43 weeks, 10-minute version): +4.9c per contract, about $9 a week, 67% of weeks profitable, ~57% round trips. Expect live results to come in lower.

| week | result | fills | contracts | round trips | P&L |
|---|---|---|---|---|---|

## Open positions (marked at current fair value)

| range | position | fair now |
|---|---|---|
| KXTRUTHSOCIAL-26DEC19-B109 | +21 | 0.2001 |
| KXTRUTHSOCIAL-26DEC19-B129 | +15 | 0.1639 |
| KXTRUTHSOCIAL-26DEC19-B69 | -25 | 0.1698 |
| KXTRUTHSOCIAL-26DEC19-T60 | -25 | 0.0987 |

Open weeks marked to fair: $6.08

## Health

- Feed: last good poll 0.2 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-10: feed 11, Kalshi 11; 2026-12-11: feed 2, Kalshi 2; 2026-12-12: feed 13, Kalshi 13)
- Posts in the last 30 min: 0
- Feed delay (2-minute poller): 1 posts: median 1.5 min, 90th pct 1.5 min, max 1.5 min
- Feed delay (10-minute poller): 1 posts: median 7.3 min, 90th pct 7.3 min, max 7.3 min
- Posts known to the model: 11985 (latest 2026-12-13 17:14:07.502000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 5 | 0.027 | 0.17 | 0.099 | 0.02 | - | 0.17/0.18 |  |
| 160+ | 5 | 0.079 | 0.11 | 0.095 | 0.02 | 0.17 | 0.09/0.11 |  |
| 80-99 | 5 | 0.228 | 0.19 | 0.209 | 0.13 | 0.28 | 0.2/0.23 |  |
| 60-79 | 5 | 0.120 | 0.22 | 0.170 | 0.09 | - | 0.22/0.28 |  |
| 140-159 | 5 | 0.107 | 0.1 | 0.104 | 0.03 | 0.18 | 0.09/0.11 |  |
| 120-139 | 5 | 0.188 | 0.14 | 0.164 | 0.09 | 0.24 | 0.07/0.12 |  |
| 100-119 | 5 | 0.250 | 0.15 | 0.200 | 0.13 | 0.28 | 0.12/0.15 |  |
