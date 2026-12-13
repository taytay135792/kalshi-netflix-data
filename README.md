# kalshi-netflix-data

Data and paper-trading experiments for Kalshi's Netflix ranking markets (#1 / #2 US show and movie), which
settle on Netflix's weekly US Top 10 chart published every Tuesday.

Read-only: public Kalshi market data and free public sources. Never signs in, never trades.

## Jobs (GitHub Actions)

**Collect Netflix Top 10 data** (`collect.yml`, Tuesdays and Wednesdays) saves Netflix's official weekly files to
`data/`: `all-weeks-countries.tsv` (US rows settle Kalshi) and `all-weeks-global.tsv`.

**Paper trade Netflix #2 markets** (`paper.yml`, every 10 minutes) runs `paper_netflix.py`, which runs:

| Part | File | What it does | Results |
| --- | --- | --- | --- |
| Rule A | `paper_netflix.py` | First 24h after each #2 market opens: paper offers to sell Yes at mid x 0.65 + 10c on titles listed at open; 5 per fill, 25 per title | `data/summary.md` |
| Rule B | `paper_model.py` | First 48h: offers at mid + 2c only where the model's fair value is 5c+ below; same sizes; never bids | `data/paper_model/summary.md` |
| Shadow model | `netflix_model.py` + `model_params.json` | Prices every title's P(#1) / P(#2) once at each market's open; scores itself after settlement | `data/model/scorecard.md` |
| Wikipedia | `fetch_pageviews.py` | Daily page views for every listed title (title matches in `data/wiki/article_map.csv`, fixes in `data/wiki/overrides.csv`) | `data/wiki/` |
| TMDB + YouTube | `fetch_media.py` | Release details, daily popularity and trending (TMDB); Netflix channel trailer stats (YouTube). Needs the `TMDB_API_KEY` / `YOUTUBE_API_KEY` secrets | `data/media/` |

A paper fill = a real Kalshi trade where the buyer paid more than our offer while it was live (at most 30 minutes
old). Each fill is scored after settlement, including Kalshi's maker fee.

## Backtests (Dec 2025 - Dec 2026, judged on weeks the rules were not fitted on)

- Rule A, first 24h: about +15c per contract, ~73% of weeks profitable; small and concentrated in a few weeks.
- Rule B, first 48h: $1,222 vs rule A's $991 on the test weeks (and $1,292 vs $1,055 on the training weeks).
- Model log loss at open vs the market 24h later: #1 1.40 vs 1.46; #2 1.93 vs 2.24 (with the #1 market's prices: 1.70).
