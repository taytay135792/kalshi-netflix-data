"""Research input for the Truth Social post-count markets (KXTRUTHSOCIAL / KXTRUTHSOCIALD).

Every run, downloads CNN's public archive of Donald Trump's Truth Social posts
(updated about every five minutes) and keeps a light table of post times in
data/truth/posts.csv: id, created_at, first_seen (when this collector first saw it),
text length, media count and a repost guess. No post text is stored.
Read-only research; never trades.
"""
import csv
import pathlib
import re
from datetime import datetime, timezone

import requests

URL = "https://ix.cnn.io/data/truth-social/truth_archive.json"
D = pathlib.Path("data/truth")
POSTS = D / "posts.csv"
FIELDS = ["id", "created_at", "first_seen", "text_len", "media", "repost_guess", "url"]
SINCE = "2025-06-01"


def main():
    D.mkdir(parents=True, exist_ok=True)
    now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    rows = {}
    if POSTS.exists():
        with POSTS.open() as f:
            for r in csv.DictReader(f):
                rows[r["id"]] = r
    r = requests.get(URL, timeout=90)
    r.raise_for_status()
    data = r.json()
    new = 0
    for p in data:
        ca = p.get("created_at") or ""
        if ca < SINCE:
            continue
        pid = str(p.get("id"))
        text = re.sub(r"<[^>]+>", "", p.get("content") or "").strip()
        media = p.get("media") or []
        row = {
            "id": pid,
            "created_at": ca,
            "first_seen": rows.get(pid, {}).get("first_seen") or (now if rows else "backfill"),
            "text_len": len(text),
            "media": len(media) if isinstance(media, list) else 1,
            "repost_guess": int(text.startswith("RT ") or text.startswith("RT:")),
            "url": p.get("url") or "",
        }
        if pid not in rows:
            new += 1
        rows[pid] = row
    out = sorted(rows.values(), key=lambda x: x["created_at"])
    with POSTS.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        w.writerows(out)
    (D / "log.txt").write_text(f"{now} archive={len(data)} kept={len(out)} new={new}\n")
    print(f"truth: {len(out)} posts kept, {new} new")


if __name__ == "__main__":
    main()
