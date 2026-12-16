# Truth Social weekly paper market-making - 10-minute version

_Updated 2026-12-16 01:24 UTC. Paper only: nothing is traded._

Rules: bid fair-7c / offer fair+7c on every range; fair = half model, half last trade; no quotes for 30 min after a post; reduce-only after 85% of the week; 5 per fill, 25 per range.

## Settled weeks

**0 weeks, 0 contracts, P&L $0.00**
Backtest expectation (43 weeks, 10-minute version): +4.9c per contract, about $9 a week, 67% of weeks profitable, ~57% round trips. Expect live results to come in lower.

| week | result | fills | contracts | round trips | P&L |
|---|---|---|---|---|---|

## Open positions (marked at current fair value)

| range | position | fair now |
|---|---|---|
| KXTRUTHSOCIAL-26DEC19-B109 | +22 | 0.0725 |
| KXTRUTHSOCIAL-26DEC19-B129 | +15 | 0.0287 |
| KXTRUTHSOCIAL-26DEC19-B69 | -25 | 0.2743 |
| KXTRUTHSOCIAL-26DEC19-B89 | +1 | 0.1616 |
| KXTRUTHSOCIAL-26DEC19-T60 | -25 | 0.4631 |

Open weeks marked to fair: $-10.36

## Health

- Feed: last good poll 0.0 min ago (ok)
- Count check vs Kalshi daily settlements: ok (2026-12-12: feed 13, Kalshi 13; 2026-12-13: feed 5, Kalshi 5; 2026-12-14: feed 1, Kalshi 1)
- Posts in the last 30 min: 0
- Feed delay (2-minute poller): 2 posts: median 2.0 min, 90th pct 2.5 min, max 2.6 min
- Feed delay (10-minute poller): 2 posts: median 8.9 min, 90th pct 10.2 min, max 10.5 min
- Posts known to the model: 11986 (latest 2026-12-14 06:11:33.346000-05:00)

## Quotes this refresh

| range | count so far | model | last trade | fair | our bid | our offer | market bid/ask | note |
|---|---|---|---|---|---|---|---|---|
| <60 | 6 | 0.346 | 0.58 | 0.463 | 0.39 | - | 0.58/0.59 |  |
| 160+ | 6 | 0.002 | 0.02 | 0.011 | - | - | 0.02/0.03 | fair outside 3-97% |
| 80-99 | 6 | 0.203 | 0.12 | 0.162 | 0.09 | 0.24 | 0.11/0.12 |  |
| 60-79 | 6 | 0.329 | 0.22 | 0.274 | 0.20 | - | 0.21/0.22 |  |
| 140-159 | 6 | 0.007 | 0.03 | 0.019 | - | - | 0.02/0.03 | fair outside 3-97% |
| 120-139 | 6 | 0.027 | 0.03 | 0.029 | - | - | 0.03/0.04 | fair outside 3-97% |
| 100-119 | 6 | 0.085 | 0.06 | 0.072 | - | 0.15 | 0.05/0.06 |  |
