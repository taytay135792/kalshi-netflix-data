# Netflix #2 paper strategy B (model-checked offers) - scorecard

_Updated 2026-12-30 20:27 UTC. Paper only. Compare with data/summary.md (original rule)._

Rule: first 48h; offer Yes at mid+2c only where the model's fair is 5c+ below the offer; 5/fill, 25/title; never bid.

**Settled: 4 events, 214 contracts, P&L $-14.44 (-6.7c/contract)**
Profitable events: 1 of 4

Backtest (Dec 12): train $1,292 vs original $1,055; test $1,222 vs original $991.

| event | winner | B fills | B contracts | B P&L | original rule P&L |
|---|---|---|---|---|---|
| KXNETFLIXRANKSHOWRUNNERUP-26DEC28 | Emily in Paris: Season 6 | 7 | 25 | $-11.65 | $7.40 |
| KXNETFLIXRANKMOVIERUNNERUP-26DEC28 | The Further Mis-Adventures of Cliff Booth | 20 | 67 | $-0.22 | $16.36 |
| KXNETFLIXRANKSHOWRUNNERUP-26DEC21 | Raising The Cannons: Season 1 | 17 | 50 | $8.37 | $10.35 |
| KXNETFLIXRANKMOVIERUNNERUP-26DEC21 | Give Me Some Sugah | 21 | 72 | $-10.94 | $4.44 |

Open fills (unsettled): 28

## Offers posted this run

| title | market bid/ask | model fair | our offer | hours since open |
|---|---|---|---|---|
| THE FURTHER MIS-ADVENTURES OF CLIFF BOOTH | 0.69 / 0.72 | 0.34 | 0.73 | 24.4 |
| Goliath: Season 1 | 0.21 / 0.25 | 0.17 | 0.25 | 24.4 |
| Emily in Paris: Season 6 | 0.21 / 0.24 | 0.11 | 0.25 | 24.4 |
| Raising The Cannons: Season 1 | 0.12 / 0.25 | 0.08 | 0.21 | 24.4 |
