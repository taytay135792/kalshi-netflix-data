"""
Daily Wikipedia page views for every title Kalshi has listed in its Netflix #1 / #2 markets.
Free, official Wikimedia API; read-only. Launched in the background by paper_netflix.py once a day.

  data/wiki/article_map.csv   Kalshi title -> Wikipedia article (+ runner-up candidates, so bad matches can be fixed)
  data/wiki/overrides.csv     optional manual fixes: title,article  (create/edit by hand; wins over the search)
  data/wiki/pageviews.csv     article, date, views  (all-access, users only, en.wikipedia), from 2024-12-01
  data/wiki/log.txt
"""
import csv, json, pathlib, re, time, urllib.parse
from datetime import datetime, timedelta, timezone
import requests

KALSHI = "https://api.elections.kalshi.com/trade-api/v2"
WIKI = "https://en.wikipedia.org/w/api.php"
PV = "https://wikimedia.org/api/rest_v1/metrics/pageviews/per-article/en.wikipedia/all-access/user/{a}/daily/{s}/{e}"
UA = {"User-Agent": "kalshi-netflix-research/1.0 (https://github.com/taytay135792/kalshi-netflix-data; read-only research)"}
SERIES = ["KXNETFLIXRANKSHOW", "KXNETFLIXRANKSHOWRUNNERUP", "KXNETFLIXRANKMOVIE", "KXNETFLIXRANKMOVIERUNNERUP"]
START = "20241201"
W = pathlib.Path("data/wiki"); W.mkdir(parents=True, exist_ok=True)
NOW = datetime.now(timezone.utc)
LOG = []
S = requests.Session(); S.headers.update(UA)


def log(m): LOG.append(f"{datetime.now(timezone.utc):%H:%M:%S} {m}")


def get(url, params=None):
    for a in range(6):
        try:
            r = S.get(url, params=params, timeout=30)
            if r.status_code == 429: time.sleep(2 + 3 * a); continue
            if r.status_code == 404: return None
            r.raise_for_status(); return r.json()
        except requests.RequestException:
            time.sleep(1 + a)
    return None


def kalshi_titles():
    out = {}
    for s in SERIES:
        kind = "TV" if "SHOW" in s else "Films"
        for ep, extra in (("/markets", {}), ("/historical/markets", {})):
            cur = None
            while True:
                p = {"series_ticker": s, "limit": 1000, **extra}
                if cur: p["cursor"] = cur
                d = get(KALSHI + ep, p) or {}
                for m in d.get("markets", []):
                    t = (m.get("yes_sub_title") or "").strip()
                    if t: out.setdefault(t, kind)
                cur = d.get("cursor")
                if not cur or not d.get("markets"): break
    return out


def base_name(t):
    return re.sub(r"[:\s]*(Season|Part|Volume|Limited Series|Book|Chapter|Collection)\b.*$", "", t, flags=re.I).strip(" :-") or t


def resolve(title, kind):
    base = base_name(title)
    hint = "television series" if kind == "TV" else "film"
    d = get(WIKI, {"action": "query", "list": "search", "srsearch": f"{base} {hint} Netflix", "srlimit": 5, "format": "json"}) or {}
    cands = [h["title"] for h in d.get("query", {}).get("search", [])]
    nb = re.sub(r"[^a-z0-9]", "", base.lower())
    def score(c):
        cc = re.sub(r"\(.*?\)", "", c).lower(); cn = re.sub(r"[^a-z0-9]", "", cc)
        s = 0
        if cn == nb: s += 10
        elif nb and (nb in cn or cn in nb): s += 5
        if kind == "TV" and re.search(r"\((\d{4} )?(tv|television|miniseries|series)", c, re.I): s += 3
        if kind == "Films" and re.search(r"\((\d{4} )?film\)", c, re.I): s += 3
        if c.lower().startswith(("list of", "season")): s -= 5
        return s
    ranked = sorted(cands, key=lambda c: -score(c))
    best = ranked[0] if ranked and score(ranked[0]) >= 5 else ""
    return best, ranked[:3]


def main():
    titles = kalshi_titles(); log(f"kalshi titles: {len(titles)}")
    mp = {r["title"]: r for r in csv.DictReader(open(W / "article_map.csv"))} if (W / "article_map.csv").exists() else {}
    ov = {r["title"]: r["article"] for r in csv.DictReader(open(W / "overrides.csv"))} if (W / "overrides.csv").exists() else {}
    for t, kind in titles.items():
        if t in mp and mp[t].get("article") and t not in ov: continue
        if t in ov:
            mp[t] = dict(title=t, kind=kind, article=ov[t], source="override", candidates="")
            continue
        art, cands = resolve(t, kind); time.sleep(0.1)
        mp[t] = dict(title=t, kind=kind, article=art, source="search", candidates=" | ".join(cands))
    with open(W / "article_map.csv", "w", newline="") as f:
        w = csv.DictWriter(f, ["title", "kind", "article", "source", "candidates"]); w.writeheader(); w.writerows(sorted(mp.values(), key=lambda r: r["title"]))
    log(f"mapped {sum(1 for r in mp.values() if r['article'])} of {len(mp)} titles")
    # page views: refetch the last 10 days for everyone (Wikimedia fills in late), full history for new articles
    have = {}
    pvf = W / "pageviews.csv"
    rows = list(csv.DictReader(open(pvf))) if pvf.exists() else []
    for r in rows: have.setdefault(r["article"], set()).add(r["date"])
    end = (NOW - timedelta(days=1)).strftime("%Y%m%d"); recent = (NOW - timedelta(days=10)).strftime("%Y%m%d")
    keep = {(r["article"], r["date"]): r for r in rows}
    n = 0
    for art in sorted({r["article"] for r in mp.values() if r["article"]}):
        s = recent if art in have else START
        d = get(PV.format(a=urllib.parse.quote(art.replace(" ", "_"), safe=""), s=s, e=end))
        for it in (d or {}).get("items", []):
            dt = it["timestamp"][:8]; keep[(art, dt)] = dict(article=art, date=dt, views=it["views"])
        n += 1; time.sleep(0.05)
    with open(pvf, "w", newline="") as f:
        w = csv.DictWriter(f, ["article", "date", "views"]); w.writeheader(); w.writerows(sorted(keep.values(), key=lambda r: (r["article"], r["date"])))
    log(f"pageviews: {n} articles, {len(keep)} rows")
    (W / "log.txt").write_text("\n".join(LOG) + "\n")
    (W / "downloaded.txt").write_text(NOW.strftime("%Y-%m-%d"))


def maybe_launch():
    """Called from paper_netflix.py: start main() in the background at most once a day."""
    import subprocess, sys
    stamp, lock = W / "downloaded.txt", pathlib.Path("/tmp/nf_wiki.lock")
    if stamp.exists() and stamp.read_text().strip() == NOW.strftime("%Y-%m-%d"): return
    if lock.exists() and time.time() - lock.stat().st_mtime < 3 * 3600: return
    lock.write_text(NOW.isoformat())
    subprocess.Popen([sys.executable, "-c", "import fetch_pageviews,pathlib\ntry: fetch_pageviews.main()\nfinally: pathlib.Path('/tmp/nf_wiki.lock').unlink(missing_ok=True)"],
                     stdout=open(W / "stdout.txt", "w"), stderr=subprocess.STDOUT, start_new_session=True)


if __name__ == "__main__":
    main()
