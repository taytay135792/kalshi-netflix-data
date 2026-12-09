# kalshi-netflix-data

Weekly snapshot of Netflix's official Top 10 data files, the settlement source
for Kalshi's Netflix ranking markets (#1 / #2 US show and movie).

A GitHub Actions job (`.github/workflows/collect.yml`) runs `fetch_netflix.py`
every Tuesday and Wednesday and commits the files to `data/`:

- `all-weeks-countries.tsv` - weekly Top 10 by country (rank only; US rows settle Kalshi)
- `all-weeks-global.tsv` - global weekly Top 10 with hours viewed and views
- `most-popular.tsv` - Netflix's all-time most popular list
- `status.json` - when the last fetch ran and what it got

Run it by hand from the Actions tab ("Run workflow").
