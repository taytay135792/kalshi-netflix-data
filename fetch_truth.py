"""Research input for the Truth Social post-count markets (KXTRUTHSOCIAL / KXTRUTHSOCIALD).

Main source: the public RSS feed of the Trump's Truth archive (trumpstruth.org, a project of
Defending Democracy Together; robots.txt allows all). Polled two ways so their delays can be compared:
  * every 10 minutes, from the Netflix job's normal cycle (main())
  * every 2 minutes, by a background poller the job starts once per run (maybe_launch_fast())
For each post we keep only times and flags, never the text:
  data/truth/tt_posts.csv  id, created_at (from the post id), pub_date, post_type, removed,
                           first_seen_10, first_seen_2, removed_seen
  data/truth/tt_polls.csv  one row per poll: time, mode, HTTP status, items, newest post, seconds taken
CNN's archive (stalled since Dec 10) is still checked every 10 minutes into data/truth/posts.csv
so we notice if it resumes. Read-only research; never trades.
"""
import csv
import fcntl
import os
import pathlib
import re
import shutil
import subprocess
import sys
import time
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime

import requests

D = pathlib.Path("data/truth")
FEED = "https://www.trumpstruth.org/feed"
UA = {"User-Agent": "kalshi-research-bot (read-only; github.com/taytay135792/kalshi-netflix-data)"}
# Polls write to a working copy in /tmp; the 10-minute cycle copies it into data/truth.
# That way the files git commits only change while the job's own Python step runs.
S = pathlib.Path("/tmp/truth_state")
TT = S / "tt_posts.csv"
POLLS = S / "tt_polls.csv"
TT_FIELDS = ["id", "created_at", "pub_date", "post_type", "removed",
             "first_seen_10", "first_seen_2", "removed_seen"]
POLL_FIELDS = ["ts", "mode", "status", "items", "newest_created", "secs"]
LOCK = pathlib.Path("/tmp/truth_poll.lock")
FAST_LOCK = pathlib.Path("/tmp/truth_fast.pid")
FAST_MIN = 2
FAST_HOURS = 5.6                    # a bit less than one job run (340 min)

CNN = "https://ix.cnn.io/data/truth-social/truth_archive.json"
POSTS = D / "posts.csv"
FIELDS = ["id", "created_at", "first_seen", "text_len", "media", "repost_guess", "url"]
SINCE = "2025-06-01"


def now_s():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def id_time(pid):
    """Truth Social ids are Mastodon-style: milliseconds since 1970 in the bits above 16."""
    try:
        ms = int(pid) >> 16
        return datetime.fromtimestamp(ms / 1000, timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%f")[:-3] + "Z"
    except Exception:
        return ""


def write_atomic(path, fields, rows):
    tmp = path.with_suffix(".tmp")
    with tmp.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)
    os.replace(tmp, path)


def append(path, fields, row):
    new = not path.exists()
    with path.open("a", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        if new:
            w.writeheader()
        w.writerow(row)


def parse_feed(text):
    root = ET.fromstring(text)
    out = []
    for it in root.iter("item"):
        vals = {}
        for ch in it:
            tag = ch.tag.split("}")[-1]
            if tag not in vals:
                vals[tag] = (ch.text or "").strip()
        pid = vals.get("originalId") or ""
        if not pid:
            m = re.search(r"(\d{15,})", vals.get("originalUrl", "") + " " + vals.get("guid", "") + " " + vals.get("link", ""))
            pid = m.group(1) if m else (vals.get("guid") or vals.get("link") or "")
        try:
            pub = parsedate_to_datetime(vals.get("pubDate", "")).astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        except Exception:
            pub = ""
        out.append(dict(id=pid, pub_date=pub, post_type=vals.get("postType", ""),
                        removed=vals.get("removed", "").lower() in ("true", "1", "yes")))
    return out


def init_state():
    S.mkdir(parents=True, exist_ok=True)
    for name in ("tt_posts.csv", "tt_polls.csv"):
        if not (S / name).exists() and (D / name).exists():
            shutil.copy(D / name, S / name)


def publish():
    D.mkdir(parents=True, exist_ok=True)
    with open(LOCK, "w") as lk:
        fcntl.flock(lk, fcntl.LOCK_EX)
        for name in ("tt_posts.csv", "tt_polls.csv"):
            if (S / name).exists():
                shutil.copy(S / name, D / name)
        if (S / "backfill_done").exists() and not BF_DONE.exists():
            shutil.copy(HIST, D / "tt_history.csv")
            shutil.copy(S / "backfill_check.md", D / "backfill_check.md")
            BF_DONE.write_text((S / "backfill_done").read_text())


def poll(mode, limit):
    t0 = time.time()
    status, items = "", []
    try:
        r = requests.get(FEED, params={"limit": limit}, headers=UA, timeout=60)
        status = r.status_code
        if r.ok:
            items = parse_feed(r.text)
    except Exception as e:
        status = f"error: {type(e).__name__}"
    ts = now_s()
    with open(LOCK, "w") as lk:
        fcntl.flock(lk, fcntl.LOCK_EX)
        init_state()
        rows = {}
        if TT.exists():
            with TT.open() as f:
                rows = {r["id"]: r for r in csv.DictReader(f)}
        first_ever = not rows
        col = "first_seen_2" if mode == "2min" else "first_seen_10"
        for it in items:
            r = rows.get(it["id"])
            if r is None:
                r = dict(id=it["id"], created_at=id_time(it["id"]) or it["pub_date"], pub_date=it["pub_date"],
                         post_type=it["post_type"], removed="0", first_seen_10="", first_seen_2="", removed_seen="")
                rows[it["id"]] = r
            if not r.get(col):
                other = r.get("first_seen_10" if col == "first_seen_2" else "first_seen_2")
                r[col] = "backfill" if (first_ever or other == "backfill") else ts
            if it["removed"] and r.get("removed") != "1":
                r["removed"], r["removed_seen"] = "1", ts
        write_atomic(TT, TT_FIELDS, sorted(rows.values(), key=lambda x: x["created_at"]))
        newest = max((id_time(i["id"]) or i["pub_date"] for i in items), default="")
        append(POLLS, POLL_FIELDS, dict(ts=ts, mode=mode, status=status, items=len(items),
                                         newest_created=newest, secs=round(time.time() - t0, 1)))
    return status, len(items)


def fast_loop():
    end = time.time() + FAST_HOURS * 3600
    while time.time() < end:
        start = time.time()
        try:
            poll("2min", 50)
        except Exception as e:
            print("fast poll failed:", e, flush=True)
        time.sleep(max(5, FAST_MIN * 60 - (time.time() - start)))


def maybe_launch_fast():
    """Start the 2-minute poller once per job run (the runner is fresh each run)."""
    if FAST_LOCK.exists():
        try:
            os.kill(int(FAST_LOCK.read_text()), 0)
            return                                    # still running
        except Exception:
            pass
    p = subprocess.Popen([sys.executable, "-c", "import fetch_truth; fetch_truth.fast_loop()"],
                         stdout=open("/tmp/truth_fast.log", "a"), stderr=subprocess.STDOUT,
                         start_new_session=True)
    FAST_LOCK.write_text(str(p.pid))


# ---------------------------------------------------------------- one-time history backfill
HIST_FIELDS = ["id", "created_at", "pub_date", "post_type", "removed"]
HIST = S / "tt_history.csv"
BF_DONE = D / "backfill_done.txt"
BF_PID = pathlib.Path("/tmp/truth_backfill.pid")
BF_START = "2025-06-01"


def backfill():
    """Pull the feed's history in overlapping 3-day windows (1 request a second), then compare
    daily counts with CNN's archive where both exist. Writes to /tmp; publish() copies it."""
    from datetime import date, timedelta
    S.mkdir(parents=True, exist_ok=True)
    rows, log = {}, []
    d, end = date.fromisoformat(BF_START), datetime.now(timezone.utc).date() + timedelta(days=1)

    def fetch(a, b):
        for attempt in range(4):
            try:
                r = requests.get(FEED, params={"start_date": a.isoformat(), "end_date": b.isoformat(), "limit": 500},
                                 headers=UA, timeout=90)
                if r.ok:
                    return parse_feed(r.text)
                log.append(f"{a} {b} status {r.status_code}")
            except Exception as e:
                log.append(f"{a} {b} {type(e).__name__}")
            time.sleep(5 * (attempt + 1))
        return None

    while d <= end:
        a, b = d - timedelta(days=1), d + timedelta(days=2)
        items = fetch(a, b)
        if items is not None and len(items) >= 500:          # window too busy: go day by day
            items = []
            for k in range(4):
                more = fetch(a + timedelta(days=k), a + timedelta(days=k + 1)) or []
                items += more
                time.sleep(1)
        for it in items or []:
            rows[it["id"]] = dict(id=it["id"], created_at=id_time(it["id"]) or it["pub_date"],
                                  pub_date=it["pub_date"], post_type=it["post_type"],
                                  removed="1" if it["removed"] else "0")
        d += timedelta(days=3)
        time.sleep(1)
    write_atomic(HIST, HIST_FIELDS, sorted(rows.values(), key=lambda x: x["created_at"]))
    check = compare_with_cnn(rows)
    (S / "backfill_check.md").write_text(check + ("\n\nErrors:\n" + "\n".join(log[:50]) if log else "") + "\n")
    (S / "backfill_done").write_text(now_s())


def compare_with_cnn(rows):
    import collections
    from zoneinfo import ZoneInfo
    et = ZoneInfo("America/New_York")
    day = lambda s: datetime.fromisoformat(s.replace("Z", "+00:00")).astimezone(et).date()
    tt = collections.Counter(day(r["created_at"]) for r in rows.values() if r["removed"] == "0")
    cn = collections.Counter()
    if POSTS.exists():
        with POSTS.open() as f:
            for r in csv.DictReader(f):
                cn[day(r["created_at"])] += 1
    both = sorted(set(tt) & set(cn))
    if not both:
        return f"Backfill: {len(rows)} posts. No overlap with CNN to compare."
    last_cnn = max(cn)
    both = [x for x in both if x < last_cnn]
    diff = [(x, tt[x], cn[x]) for x in both if tt[x] != cn[x]]
    lines = [f"# Feed history backfill check ({now_s()})", "",
             f"Trump's Truth feed: {len(rows)} posts since {BF_START} "
             f"({sum(1 for r in rows.values() if r['removed'] == '1')} marked removed).",
             f"Days compared with CNN's archive: {len(both)}; identical daily counts: {len(both) - len(diff)}; "
             f"total posts feed {sum(tt[x] for x in both)} vs CNN {sum(cn[x] for x in both)}.", "",
             "| ET day | feed | CNN |", "|---|---|---|"]
    lines += [f"| {x} | {a} | {b} |" for x, a, b in diff[:60]]
    return "\n".join(lines)


def maybe_launch_backfill():
    if BF_DONE.exists() or (S / "backfill_done").exists():
        return
    if BF_PID.exists():
        try:
            os.kill(int(BF_PID.read_text()), 0)
            return
        except Exception:
            pass
    p = subprocess.Popen([sys.executable, "-c", "import fetch_truth; fetch_truth.backfill()"],
                         stdout=open("/tmp/truth_backfill.log", "a"), stderr=subprocess.STDOUT,
                         start_new_session=True)
    BF_PID.write_text(str(p.pid))


def cnn():
    rows = {}
    if POSTS.exists():
        with POSTS.open() as f:
            for r in csv.DictReader(f):
                rows[r["id"]] = r
    had = bool(rows)
    r = requests.get(CNN, timeout=90)
    r.raise_for_status()
    data = r.json()
    ts, new = now_s(), 0
    for p in data:
        ca = p.get("created_at") or ""
        if ca < SINCE:
            continue
        pid = str(p.get("id"))
        text = re.sub(r"<[^>]+>", "", p.get("content") or "").strip()
        media = p.get("media") or []
        if pid not in rows:
            new += 1
        rows[pid] = {"id": pid, "created_at": ca,
                     "first_seen": rows.get(pid, {}).get("first_seen") or (ts if had else "backfill"),
                     "text_len": len(text), "media": len(media) if isinstance(media, list) else 1,
                     "repost_guess": int(text.startswith("RT ") or text.startswith("RT:")),
                     "url": p.get("url") or ""}
    write_atomic(POSTS, FIELDS, sorted(rows.values(), key=lambda x: x["created_at"]))
    (D / "log.txt").write_text(f"{ts} cnn archive={len(data)} kept={len(rows)} new={new}\n")


def main():
    D.mkdir(parents=True, exist_ok=True)
    st, n = poll("10min", 100)
    publish()
    print(f"trumpstruth feed: status {st}, {n} items")
    try:
        maybe_launch_fast()
    except Exception as e:
        print("fast poller launch failed:", e)
    try:
        maybe_launch_backfill()
    except Exception as e:
        print("backfill launch failed:", e)
    try:
        cnn()
    except Exception as e:
        print("cnn archive failed:", e)
    try:
        import paper_truth
        paper_truth.main_10()            # weekly paper trader, 10-minute version
        paper_truth.maybe_launch_fast()  # 2-minute version, background, once per job run
        paper_truth.publish_fast()
    except Exception as e:
        print("truth paper trader failed:", e)


if __name__ == "__main__":
    main()
