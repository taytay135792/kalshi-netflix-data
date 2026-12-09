# kalshi-netflix-data

Data and a paper market-making experiment for Kalshi's Netflix ranking markets
(#1 / #2 US show and movie), which settle on Netflix's weekly Top 10 chart
published every Tuesday.

## Jobs (GitHub Actions)

**Collect Netflix Top 10 data** (`collect.yml`, Tuesdays and Wednesdays) saves
Netflix's official weekly data files to `data/`:
`all-weeks-countries.tsv` (US rows settle Kalshi) and `all-weeks-global.tsv`.

**Paper trade Netflix #2 markets** (`paper.yml`, every 30 minutes) runs
`paper_netflix.py`:

- In the first 48 hours after each week's #2 show and #2 movie markets open,
  posts paper offers to sell Yes on every title Kalshi listed at open, at
  market mid x 0.65 + 10c (never at or below the best bid).
- Checks Kalshi's real trades: a buyer paying more than the offer is a paper
  fill (up to 5 contracts per trade, 25 per title).
- After Netflix's chart settles the market, scores each fill including the
  maker fee.

Results: `data/summary.md` (scorecard), `data/fills.csv`, `data/quotes.csv`,
`data/pnl_by_event.csv`.

Backtest (Dec 2025 - Dec 2026, rules fit on the first half): about +5c per
contract and ~65% of weeks profitable on the held-out half.

Read-only: uses Kalshi's public market data. Never signs in, never trades.
