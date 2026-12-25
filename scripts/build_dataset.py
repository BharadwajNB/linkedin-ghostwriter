"""Rank LinkedIn posts within each author and keep the top 30%.

Usage: python build_dataset.py <posts.json> <profiles.csv> <out_dir>

Engagement = reactions + comments + shares. Posts are ranked within each
author and the top 30% per author (rounded up) are kept, so large accounts
don't crowd out small ones. Input fields: references/build_your_own_playbook.md
"""
import csv
import json
import math
import sys
from collections import defaultdict
from pathlib import Path

if len(sys.argv) != 4:
    sys.exit(__doc__)

raw_path, profiles_path, out_dir = map(Path, sys.argv[1:4])
out_dir.mkdir(parents=True, exist_ok=True)

groups = {}
with profiles_path.open(encoding="utf-8-sig") as f:
    for row in csv.DictReader(f):
        slug = row["linkedin_url"].rstrip("/").split("/in/")[-1].lower()
        groups[slug] = (row["group"], row["name"])

posts = json.loads(raw_path.read_text(encoding="utf-8"))


def fmt(p):
    if p.get("postVideo"):
        return "video"
    if p.get("document"):
        return "carousel/document"
    imgs = p.get("postImages") or []
    if len(imgs) > 1:
        return "multi-image"
    if imgs:
        return "image"
    if p.get("article"):
        return "link/article"
    if p.get("repost"):
        return "quote-post"
    return "text-only"


rows = []
seen = set()
for p in posts:
    text = (p.get("content") or "").strip()
    if not text or p.get("id") in seen:
        continue
    seen.add(p.get("id"))
    target = (p.get("query") or {}).get("targetUrl", "")
    slug = target.rstrip("/").split("/in/")[-1].lower()
    group, name = groups.get(slug, ("?", (p.get("author") or {}).get("name", "")))
    eng = p.get("engagement") or {}
    likes = eng.get("likes") or 0
    comments = eng.get("comments") or 0
    shares = eng.get("shares") or 0
    lines = [l for l in text.splitlines() if l.strip()]
    rows.append({
        "author": name,
        "group": group,
        "posted_at": ((p.get("postedAt") or {}).get("date") or "")[:10],
        "reactions": likes,
        "comments": comments,
        "shares": shares,
        "engagement": likes + comments + shares,
        "format": fmt(p),
        "words": len(text.split()),
        "hook": lines[0][:300] if lines else "",
        "post_url": p.get("linkedinUrl") or "",
        "text": text,
    })

by_author = {}
for r in rows:
    by_author.setdefault(r["author"], []).append(r)

kept = []
for author, items in by_author.items():
    items.sort(key=lambda r: r["engagement"], reverse=True)
    median = sorted(r["engagement"] for r in items)[len(items) // 2] or 1
    keep_n = math.ceil(len(items) * 0.3)
    for i, r in enumerate(items, 1):
        r["rank_in_author"] = i
        r["posts_by_author"] = len(items)
        r["x_author_median"] = round(r["engagement"] / median, 2)
        r["top30"] = "yes" if i <= keep_n else "no"
        if i <= keep_n:
            kept.append(r)

cols = ["author", "group", "posted_at", "reactions", "comments", "shares",
        "engagement", "x_author_median", "rank_in_author", "posts_by_author",
        "top30", "format", "words", "hook", "post_url", "text"]

all_sorted = sorted(rows, key=lambda r: r["engagement"], reverse=True)
kept.sort(key=lambda r: (r["x_author_median"], r["engagement"]), reverse=True)

for name, data in (("all_posts_ranked.csv", all_sorted), ("top30_posts.csv", kept)):
    with (out_dir / name).open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        w.writerows(data)

print(f"posts={len(rows)} authors={len(by_author)} kept={len(kept)}")
for author, items in sorted(by_author.items(), key=lambda kv: -len(kv[1])):
    print(f"  {author}: {len(items)}")


def band(words):
    for limit, label in ((50, "under 50"), (100, "50-99"), (200, "100-199"), (300, "200-299")):
        if words < limit:
            return label
    return "300+"


def report(title, key):
    counts = defaultdict(lambda: [0, 0])
    for r in rows:
        counts[key(r)][0] += 1
        counts[key(r)][1] += r["top30"] == "yes"
    print(f"\n{title}: share of posts in the top 30%")
    for label, (total, top) in sorted(counts.items(), key=lambda kv: -kv[1][1] / kv[1][0]):
        print(f"  {label}: {top / total:.0%} of {total}")


report("Words", lambda r: band(r["words"]))
report("Format", lambda r: r["format"])
