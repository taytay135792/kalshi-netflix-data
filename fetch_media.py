"""
Extra free data for the Netflix model (read-only). Launched in the background once a day by paper_netflix.py.
Does nothing until the API keys exist as GitHub secrets and are passed to the job (see README / workflow env).

TMDB (env TMDB_API_KEY = v3 key, or TMDB_READ_TOKEN = v4 read token):
  data/media/tmdb_titles.csv     Kalshi title -> TMDB id, type, original language, genres, first air/release date,
                                 season air date + episode count + runtime for the listed season
  data/media/tmdb_daily.csv      date, tmdb id, popularity, vote_count     (daily snapshot; TMDB keeps no history)
  data/media/tmdb_trending.csv   date, rank, tmdb id, type, title          (daily US trending lists)
YouTube (env YOUTUBE_API_KEY), quota-light: only Netflix's own channel uploads
  data/media/yt_videos.csv       video id, published, title                (every upload since Dec 2024)
  data/media/yt_daily.csv        date, video id, views, likes, comments    (daily for videos < 60 days old)
"""
import csv, os, pathlib, re, time
from datetime import datetime, timedelta, timezone
import requests

M = pathlib.Path("data/media"); M.mkdir(parents=True, exist_ok=True)
NOW = datetime.now(timezone.utc); TODAY = NOW.strftime("%Y-%m-%d")
LOG = []
S = requests.Session(); S.headers.update({"User-Agent": "kalshi-netflix-research/1.0 (read-only)"})
NETFLIX_CHANNEL = "UCWOA1ZGywLbqmigxE4Qlvuw"


def log(m): LOG.append(f"{datetime.now(timezone.utc):%H:%M:%S} {m}")


def rcsv(p): return list(csv.DictReader(open(p))) if p.exists() else []


def wcsv(p, rows, fields):
    with open(p, "w", newline="") as f:
        w = csv.DictWriter(f, fields, extrasaction="ignore"); w.writeheader(); w.writerows(rows)


def acsv(p, rows, fields):
    new = not p.exists()
    with open(p, "a", newline="") as f:
        w = csv.DictWriter(f, fields, extrasaction="ignore"); new and w.writeheader(); w.writerows(rows)


def get(url, params=None, headers=None):
    for a in range(5):
        try:
            r = S.get(url, params=params, headers=headers, timeout=30)
            if r.status_code == 429: time.sleep(2 + 3 * a); continue
            if r.status_code in (401, 403): log(f"auth/quota error {r.status_code} {url}"); return None
            if r.status_code == 404: return None
            r.raise_for_status(); return r.json()
        except requests.RequestException:
            time.sleep(1 + a)
    return None


# ---------------------------------------------------------------- TMDB
def tmdb():
    key, tok = os.environ.get("TMDB_API_KEY"), os.environ.get("TMDB_READ_TOKEN")
    if not key and not tok: log("TMDB: no key - skipped"); return
    B = "https://api.themoviedb.org/3"
    H = {"Authorization": f"Bearer {tok}"} if tok else None
    def T(path, **p):
        if key and not tok: p["api_key"] = key
        return get(B + path, p, H)
    import fetch_pageviews
    titles, years = fetch_pageviews.kalshi_titles()
    have = {r["title"]: r for r in rcsv(M / "tmdb_titles.csv")}
    rows = list(have.values())
    for t, kind in titles.items():
        if t in have: continue
        base = fetch_pageviews.base_name(t); typ = "tv" if kind == "TV" else "movie"
        d = T(f"/search/{typ}", query=base, include_adult="false") or {}
        res = d.get("results", [])
        y = years.get(t)
        def sc(r):
            name = (r.get("name") or r.get("title") or "").lower(); dt = r.get("first_air_date") or r.get("release_date") or ""
            s = 10 if re.sub(r"[^a-z0-9]", "", name) == re.sub(r"[^a-z0-9]", "", base.lower()) else 0
            if y and dt[:4].isdigit(): s -= min(abs(int(dt[:4]) - y), 5) * (0.2 if typ == "movie" else 0.05)
            return s + min(r.get("popularity", 0), 100) / 1000
        best = max(res, key=sc) if res else None
        row = dict(title=t, kind=kind, tmdb_id="", type=typ)
        if best and sc(best) >= 9:
            det = T(f"/{typ}/{best['id']}") or {}
            row.update(tmdb_id=best["id"], name=det.get("name") or det.get("title"), original_language=det.get("original_language"),
                       genres="|".join(g["name"] for g in det.get("genres", [])),
                       first_date=det.get("first_air_date") or det.get("release_date"), runtime=det.get("runtime") or "",
                       n_seasons=det.get("number_of_seasons") or "", n_episodes=det.get("number_of_episodes") or "",
                       networks="|".join(n["name"] for n in det.get("networks", [])))
            sn = re.search(r"season (\d+)", t, re.I)
            if typ == "tv":
                snum = int(sn.group(1)) if sn else 1
                se = T(f"/tv/{best['id']}/season/{snum}") or {}
                eps = se.get("episodes", [])
                row.update(season=snum, season_air_date=se.get("air_date") or "", season_episodes=len(eps),
                           season_runtime=sum(e.get("runtime") or 0 for e in eps))
        rows.append(row); time.sleep(0.03)
    F = ["title", "kind", "type", "tmdb_id", "name", "original_language", "genres", "first_date", "runtime", "n_seasons",
         "n_episodes", "networks", "season", "season_air_date", "season_episodes", "season_runtime"]
    wcsv(M / "tmdb_titles.csv", rows, F)
    log(f"TMDB: {sum(1 for r in rows if r.get('tmdb_id'))} of {len(rows)} titles matched")
    # daily popularity snapshot for titles listed in the last 60 days
    recent = {t for t in titles}  # all known titles; cheap enough (1 call each)
    snap = []
    for r in rows:
        if not r.get("tmdb_id") or r["title"] not in recent: continue
        det = T(f"/{r['type']}/{r['tmdb_id']}") or {}
        if det: snap.append(dict(date=TODAY, tmdb_id=r["tmdb_id"], type=r["type"], popularity=det.get("popularity"), vote_count=det.get("vote_count")))
        time.sleep(0.02)
    old = [x for x in rcsv(M / "tmdb_daily.csv") if x["date"] != TODAY]
    wcsv(M / "tmdb_daily.csv", old + snap, ["date", "tmdb_id", "type", "popularity", "vote_count"])
    tr = []
    for typ in ("tv", "movie"):
        for page in (1, 2):
            d = T(f"/trending/{typ}/day", page=page) or {}
            for i, x in enumerate(d.get("results", []), start=1 + (page - 1) * 20):
                tr.append(dict(date=TODAY, type=typ, rank=i, tmdb_id=x["id"], title=x.get("name") or x.get("title"), popularity=x.get("popularity")))
    old = [x for x in rcsv(M / "tmdb_trending.csv") if x["date"] != TODAY]
    wcsv(M / "tmdb_trending.csv", old + tr, ["date", "type", "rank", "tmdb_id", "title", "popularity"])
    log(f"TMDB: {len(snap)} popularity snapshots, {len(tr)} trending rows")


# ---------------------------------------------------------------- YouTube (Netflix channel only)
def youtube():
    key = os.environ.get("YOUTUBE_API_KEY")
    if not key: log("YouTube: no key - skipped"); return
    B = "https://www.googleapis.com/youtube/v3"
    ch = get(B + "/channels", {"part": "contentDetails", "id": NETFLIX_CHANNEL, "key": key}) or {}
    try: uploads = ch["items"][0]["contentDetails"]["relatedPlaylists"]["uploads"]
    except (KeyError, IndexError): log("YouTube: channel lookup failed"); return
    vids = {r["video_id"]: r for r in rcsv(M / "yt_videos.csv")}
    stop = datetime(2024, 12, 1, tzinfo=timezone.utc) if not vids else NOW - timedelta(days=10)
    tok, n = None, 0
    while True:                                                   # 1 quota unit per 50 videos
        p = {"part": "snippet", "playlistId": uploads, "maxResults": 50, "key": key}
        if tok: p["pageToken"] = tok
        d = get(B + "/playlistItems", p) or {}
        items = d.get("items", [])
        oldest = None
        for it in items:
            sn = it["snippet"]; vid = sn["resourceId"]["videoId"]; pub = sn["publishedAt"]
            vids[vid] = dict(video_id=vid, published=pub, title=sn["title"]); n += 1
            oldest = pub
        tok = d.get("nextPageToken")
        if not tok or not items or (oldest and datetime.fromisoformat(oldest.replace("Z", "+00:00")) < stop): break
    wcsv(M / "yt_videos.csv", sorted(vids.values(), key=lambda r: r["published"]), ["video_id", "published", "title"])
    want = [v for v in vids.values() if datetime.fromisoformat(v["published"].replace("Z", "+00:00")) > NOW - timedelta(days=60)]
    if not (M / "yt_daily.csv").exists():                         # first run: one snapshot of every upload since Dec 2024
        want = list(vids.values())
    rows = []
    for i in range(0, len(want), 50):                             # 1 unit per 50 videos
        ids = ",".join(v["video_id"] for v in want[i:i + 50])
        d = get(B + "/videos", {"part": "statistics", "id": ids, "key": key}) or {}
        for it in d.get("items", []):
            s = it.get("statistics", {})
            rows.append(dict(date=TODAY, video_id=it["id"], views=s.get("viewCount"), likes=s.get("likeCount"), comments=s.get("commentCount")))
    old = [x for x in rcsv(M / "yt_daily.csv") if x["date"] != TODAY]
    wcsv(M / "yt_daily.csv", old + rows, ["date", "video_id", "views", "likes", "comments"])
    log(f"YouTube: {n} uploads listed, {len(vids)} known, {len(rows)} stats rows")


def main():
    for f in (tmdb, youtube):
        try: f()
        except Exception as e: log(f"{f.__name__} failed: {e}")
    (M / "log.txt").write_text("\n".join(LOG) + "\n")
    (M / "downloaded.txt").write_text(stamp_text())


def stamp_text():
    """Today's date plus which keys this job can see - so adding a key triggers a fresh run the same day."""
    return f"{TODAY} tmdb={int(bool(os.environ.get('TMDB_API_KEY') or os.environ.get('TMDB_READ_TOKEN')))} yt={int(bool(os.environ.get('YOUTUBE_API_KEY')))}"


def maybe_launch():
    import subprocess, sys
    stamp, lock = M / "downloaded.txt", pathlib.Path("/tmp/nf_media.lock")
    if stamp.exists() and stamp.read_text().strip() == stamp_text(): return
    if lock.exists() and time.time() - lock.stat().st_mtime < 3 * 3600: return
    lock.write_text(NOW.isoformat())
    subprocess.Popen([sys.executable, "-c", "import fetch_media,pathlib\ntry: fetch_media.main()\nfinally: pathlib.Path('/tmp/nf_media.lock').unlink(missing_ok=True)"],
                     stdout=open(M / "stdout.txt", "w"), stderr=subprocess.STDOUT, start_new_session=True)


if __name__ == "__main__":
    main()
