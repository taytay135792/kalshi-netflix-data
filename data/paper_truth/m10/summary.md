# Truth Social weekly paper market-making - 10-minute version

_Updated 2026-12-15 23:04 UTC. Paper only: nothing is traded._

Rules: bid fair-7c / offer fair+7c on every range; fair = half model, half last trade; no quotes for 30 min after a post; reduce-only after 85% of the week; 5 per fill, 25 per range.

## Settled weeks

**0 weeks, 0 contracts, P&L $0.00**
Backtest expectation (43 weeks, 10-minute version): +4.9c per contract, about $9 a week, 67% of weeks profitable, ~57% round trips. Expect live results to come in lower.

| week | result | fills | contracts | round trips | P&L |
|---|---|---|---|---|---|

## Open positions (marked at current fair value)

| range | position | fair now |
|---|---|---|
| KXTRUTHSOCIAL-26DEC19-B109 | +22 | 0.0775 |
| KXTRUTHSOCIAL-26DEC19-B129 | +15 | 0.0308 |
| KXTRUTHSOCIAL-26DEC19-B69 | -25 | 0.2706 |
| KXTRUTHSOCIAL-26DEC19-B89 | +1 | 0.1638 |
| KXTRUTHSOCIAL-26DEC19-T60 | -25 | 0.4415 |

Open weeks marked to fair: $-9.58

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
| <60 | 6 | 0.313 | 0.57 | 0.442 | 0.37 | - | 0.57/0.58 |  |
| 160+ | 6 | 0.003 | 0.02 | 0.011 | - | - | 0.02/0.03 | fair outside 3-97% |
| 80-99 | 6 | 0.218 | 0.11 | 0.164 | 0.09 | 0.24 | 0.11/0.12 |  |
| 60-79 | 6 | 0.331 | 0.21 | 0.271 | 0.20 | - | 0.2/0.22 |  |
| 140-159 | 6 | 0.009 | 0.03 | 0.019 | - | - | 0.03/0.04 | fair outside 3-97% |
| 120-139 | 6 | 0.032 | 0.03 | 0.031 | - | 0.11 | 0.03/0.04 |  |
| 100-119 | 6 | 0.095 | 0.06 | 0.077 | - | 0.15 | 0.06/0.07 |  |
