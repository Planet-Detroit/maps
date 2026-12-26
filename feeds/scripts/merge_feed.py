"""Merge WordPress feed pages into one RSS file with items on/after a cutoff date.

Usage: python3 -I merge_feed.py <pages_dir> <out_file> <YYYY-MM-DD>
Keeps the channel header from page1.xml and the original <item> markup verbatim,
so field names match the live feed Metrics for News already reads.
"""
import re, sys, glob, os
from email.utils import parsedate_to_datetime
from datetime import datetime, timezone

pages_dir, out_file, cutoff_s = sys.argv[1:4]
cutoff = datetime.strptime(cutoff_s, "%Y-%m-%d").replace(tzinfo=timezone.utc)

files = sorted(glob.glob(os.path.join(pages_dir, "page*.xml")),
               key=lambda f: int(re.search(r"page(\d+)", f).group(1)))
first = open(files[0], encoding="utf-8").read()
header = first[: first.index("<item>")]
header = re.sub(r"<atom:link[^>]*/>\s*", "", header)  # self link points at live feed

seen, items = set(), []
for f in files:
    text = open(f, encoding="utf-8").read()
    for item in re.findall(r"<item>.*?</item>", text, re.S):
        guid = re.search(r"<guid[^>]*>(.*?)</guid>", item, re.S).group(1).strip()
        pub = parsedate_to_datetime(re.search(r"<pubDate>(.*?)</pubDate>", item).group(1))
        if pub >= cutoff and guid not in seen:
            seen.add(guid)
            items.append((pub, item))

items.sort(key=lambda x: x[0], reverse=True)
with open(out_file, "w", encoding="utf-8") as out:
    out.write(header)
    for _, item in items:
        out.write("\t" + item + "\n")
    out.write("</channel>\n</rss>\n")

print(f"{len(items)} items, {items[-1][0].date()} to {items[0][0].date()}")
